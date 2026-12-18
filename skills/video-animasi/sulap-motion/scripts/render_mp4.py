#!/usr/bin/env python3
"""Sulap Motion — ekspor index.html menjadi MP4 LENGKAP DENGAN AUDIO, satu frame demi satu frame.

Tidak perlu Node maupun pip: cukup Python 3.8+, Google Chrome (atau Edge/Chromium), dan ffmpeg.
Chrome headless dikendalikan melalui DevTools Protocol (klien websocket memakai stdlib saja),
setiap frame dipotret sesudah timeline di-seek, sehingga tidak ada frame yang hilang. Audio
dipadukan dari window.AUDIO_PLAN (VO per adegan + efek suara + musik opsional) lalu
dinormalisasi ke sekitar -15 LUFS (patokan YouTube/Reels).

Cara pakai (bisa dijalankan dari folder mana pun):
  python3 render_mp4.py <folder-proyek>                  # 30 fps, hasil <nama-folder>.mp4
  python3 render_mp4.py <folder-proyek> --fps 60
  python3 render_mp4.py <folder-proyek> --sampai 5       # hanya 5 detik pertama (uji cepat)
  python3 render_mp4.py <folder-proyek> --out promo.mp4
  python3 render_mp4.py <folder-proyek> --tanpa-audio
  python3 render_mp4.py <folder-proyek> --tegak          # versi 9:16 (membuka halaman dengan ?r=916)
  python3 render_mp4.py <folder-proyek> --port 9400      # port DevTools tertentu (bawaan: port bebas otomatis)
  python3 render_mp4.py <folder-proyek> --dari 12 --sampai 20   # hanya rentang 12–20 dtk (uji satu bagian)
  python3 render_mp4.py <folder-proyek> --padu-ulang     # AUDIO_PLAN diubah saja: audio dipadu ulang ke MP4 yang ada, tanpa render frame
  python3 render_mp4.py <folder-proyek> --crf 23         # berkas lebih kecil (bawaan 17; gaya berbutir/berderau makan banyak bit)
  python3 render_mp4.py <folder-proyek> --hemat          # 720p + crf 23: berkas kecil untuk HP dan lampiran chat

Render dikerjakan per segmen 10 detik di folder .render-<nama>/ dalam proyek. Bila terputus (Chrome crash,
laptop tidur, Ctrl+C), jalankan perintah yang sama lagi: segmen yang sudah jadi dilewati. Chrome yang
terputus di tengah segmen dibuka ulang otomatis. Beberapa render boleh berjalan bersamaan.

Kebutuhan halaman (sudah tersedia di semua starter Sulap Motion):
  window.OPENER = { ready, DURATION, seek(t) [, seekFrame(t) -> Promise] [, W, H] }
  window.AUDIO_PLAN = { vo:[{at,src,vol}], sfx:[{at,src,vol[,dari][,panjang][,pudar]}], music:null|{src,vol[,loop][,pudar]},
                       loops:[{src,from,to,vol}] }   (opsional)
Sesudah render: jumlah frame dan puncak sejati audio dicek; puncak di atas -1 dBTP diturunkan otomatis. Efek yang menutup VO
(kurang dari 6 dB di bawah VO saat bersamaan) diberi peringatan. vol boleh > 1 di MP4 (pratinjau browser berhenti di 1).
Lokasi program lain: env CHROME=/path/ke/chrome, FFMPEG=/path/ke/ffmpeg.
"""
import argparse, array, base64, itertools, json, math, mimetypes, os, signal, pathlib, platform, re, shutil, socket, struct, subprocess, sys, tempfile, time, urllib.parse, urllib.request

SEG_DTK = 10   # panjang satu segmen render
SANDBOX = False   # True: Chrome lewat pipa, berkas proyek disajikan lewat DevTools (sandbox yang memblokir port lokal dan file://)
ASAL = 'https://proyek.sulap/'   # asal semu untuk mode sandbox; permintaannya dilayani dari folder proyek, tanpa jaringan
GL_LUNAK = False   # True: WebGL lewat SwiftShader (komputer/kontainer tanpa GPU dan tanpa layar)
FLAG_GL_LUNAK = ['--ozone-platform=headless', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
                 '--disable-gpu-sandbox']
TANPA_PROKSI = urllib.request.build_opener(urllib.request.ProxyHandler({}))   # 127.0.0.1 tidak boleh lewat proxy env
CEK_WEBGL = ("(()=>{const c=document.createElement('canvas');const g=c.getContext('webgl');if(!g)return '';"
             "const e=g.getExtension('WEBGL_debug_renderer_info');return e?g.getParameter(e.UNMASKED_RENDERER_WEBGL):'ya'})()")


MULAI = time.time()   # awal skrip, untuk --batas-detik
TUNGGU_CHROME = 30    # detik menunggu Chrome hidup (diperpendek di --diagnosa)


METODE = os.environ.get('SM_MUAT') or None   # metode muat yang terbukti jalan: file, asal, sisip, http
SIAP = '!!(window.OPENER && window.OPENER.ready && (!window.OPENER.clipsReady || window.OPENER.clipsReady()))'
BERKAS_LOKAL = re.compile(r"""(["'(])((?:\./)?[\w\-./%]+\.(?:png|jpe?g|webp|svg|gif|mp4|webm|woff2?|ttf|otf|json))(["')])""")


class TanpaWebGL(Exception):
    pass


class BatasWaktu(BaseException):   # dari alarm --batas-detik; BaseException supaya tidak tertelan except Exception
    pass


def kebijakan_chromium():
    """Isi berkas kebijakan Chromium terpasang (Linux): {path: dict}."""
    import glob
    hasil = {}
    for d in ('/etc/chromium/policies/managed', '/etc/opt/chrome/policies/managed', '/etc/chromium/policies/recommended',
              '/etc/chromium-browser/policies/managed'):
        for g in sorted(glob.glob(d + '/*.json')):
            try:
                hasil[g] = json.load(open(g, encoding='utf-8'))
            except Exception as e:
                hasil[g] = {'galat': str(e)}
    return hasil


def blokir_semua_url():
    """True bila kebijakan URLBlocklist berisi "*": file://, asal semu, dan server lokal pasti ditolak, jadi pakai sisip."""
    return any('*' in (j.get('URLBlocklist') or []) for j in kebijakan_chromium().values())


def data_uri(f):
    return f'data:{mimetypes.guess_type(f.name)[0] or "application/octet-stream"};base64,' + base64.b64encode(f.read_bytes()).decode()


def sisipkan(f):
    """Satu HTML tanpa rujukan berkas: skrip/CSS lokal disisipkan, berkas lain jadi data URI (untuk Page.setDocumentContent)."""
    akar, h = f.parent.resolve(), f.read_text(encoding='utf-8')

    def lokal(rel):
        g = (akar / urllib.parse.unquote(rel)).resolve()
        return g if g.is_file() and str(g).startswith(str(akar)) else None

    def skrip(m):
        g = lokal(m.group(3))
        if not g:
            return m.group(0)
        return f'<script{m.group(1)}{m.group(4)}>' + g.read_text(encoding='utf-8').replace('</script', '<\\/script') + '</script>'
    h = re.sub(r'<script([^>]*?)\ssrc=(["\'])(?!https?:|data:)([^"\']+)\2([^>]*)>\s*</script>', skrip, h)

    def gaya(m):
        g = lokal(m.group(1))
        return '<style>' + g.read_text(encoding='utf-8') + '</style>' if g else m.group(0)
    h = re.sub(r'<link[^>]*?rel=["\']stylesheet["\'][^>]*?href=["\'](?!https?:)([^"\']+)["\'][^>]*>', gaya, h)
    return BERKAS_LOKAL.sub(lambda m: m.group(1) + data_uri(lokal(m.group(2))) + m.group(3) if lokal(m.group(2)) else m.group(0), h)


class Server:
    """Server HTTP kecil di 127.0.0.1 untuk metode muat http (dijangkau Chrome sebagai http://proyek.sulap:<port>/)."""
    aktif = None

    def __init__(self, akar):
        import functools, threading
        from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

        class Diam(SimpleHTTPRequestHandler):
            def log_message(self, *a):
                pass
        self.srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Diam, directory=str(akar)))
        self.port, self.akar = self.srv.server_address[1], akar
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()


def find_chrome():
    env = os.environ.get('CHROME')
    if env and os.path.exists(env):
        return env
    sysname = platform.system()
    cands = []
    if sysname == 'Darwin':
        cands = ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
                 '/Applications/Chromium.app/Contents/MacOS/Chromium',
                 '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
                 '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser']
    elif sysname == 'Windows':
        for base in [os.environ.get('PROGRAMFILES', r'C:\Program Files'), os.environ.get('PROGRAMFILES(X86)', r'C:\Program Files (x86)'),
                     os.environ.get('LOCALAPPDATA', '')]:
            cands += [os.path.join(base, r'Google\Chrome\Application\chrome.exe'),
                      os.path.join(base, r'Microsoft\Edge\Application\msedge.exe')]
    for c in cands:
        if c and os.path.exists(c):
            return c
    for name in ['google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'chrome', 'msedge']:
        p = shutil.which(name)
        if p:
            return p
    sys.exit('Chrome belum terpasang. Instal Google Chrome, atau atur env CHROME=/path/ke/chrome.')


def find_ffmpeg():
    env = os.environ.get('FFMPEG')
    if env and os.path.exists(env):
        return env
    p = shutil.which('ffmpeg')
    if p:
        return p
    sys.exit('ffmpeg belum terpasang. Instal terlebih dulu: Mac "brew install ffmpeg", Windows "winget install Gyan.FFmpeg", '
             'kemudian jalankan lagi. (Bisa juga atur env FFMPEG=/path/ke/ffmpeg.)')


class CDP:
    """Panggilan DevTools Protocol bersama untuk websocket (port) dan pipa (mode sandbox)."""
    sid = None    # sessionId tab (mode pipa)
    akar = None   # folder proyek yang disajikan di ASAL (mode sandbox)

    def call(self, method, **params):
        self.id += 1
        mid = self.id
        m = {'id': mid, 'method': method, 'params': params}
        if self.sid:
            m['sessionId'] = self.sid
        self.send(json.dumps(m))
        while True:
            m = json.loads(self.recv())
            if m.get('method') == 'Fetch.requestPaused':
                self.layani(m['params'])
            elif m.get('method') == 'Runtime.exceptionThrown':
                d = m['params']['exceptionDetails']
                msg = str((d.get('exception') or {}).get('description') or d.get('text')).split('\n')[0]
                self.errors.append(msg + (f" (baris {d['lineNumber'] + 1})" if 'lineNumber' in d else ''))
            elif m.get('method') == 'Inspector.targetCrashed':
                raise ConnectionError('tab Chrome crash')
            elif m.get('id') == mid:
                if 'error' in m:
                    raise RuntimeError(m['error'])
                return m.get('result', {})

    def layani(self, prm):
        """Mode sandbox: permintaan ke ASAL dijawab dari berkas di folder proyek (tanpa server dan tanpa file://)."""
        rel = urllib.parse.unquote(urllib.parse.urlsplit(prm['request']['url']).path).lstrip('/')
        f = (self.akar / rel).resolve() if self.akar else None
        ok = f is not None and f.is_file() and str(f).startswith(str(self.akar))
        body = base64.b64encode(f.read_bytes()).decode() if ok else ''
        tipe = (mimetypes.guess_type(f.name)[0] if ok else None) or 'application/octet-stream'
        self.id += 1
        m = {'id': self.id, 'method': 'Fetch.fulfillRequest', 'params': {
            'requestId': prm['requestId'], 'responseCode': 200 if ok else 404, 'body': body,
            'responseHeaders': [{'name': 'Content-Type', 'value': tipe}, {'name': 'Access-Control-Allow-Origin', 'value': '*'}]}}
        if self.sid:
            m['sessionId'] = self.sid
        self.send(json.dumps(m))


class Pipa(CDP):
    """DevTools lewat --remote-debugging-pipe (fd 3 dan 4): jalan walau port localhost diblokir."""

    def __init__(self, r, w):
        self.r, self.w, self.buf, self.id, self.errors = r, w, b'', 0, []

    def send(self, text):
        os.write(self.w, text.encode() + b'\0')

    def recv(self):
        import select
        while b'\0' not in self.buf:
            if not select.select([self.r], [], [], TUNGGU_CHROME * 4)[0]:
                raise ConnectionError('Chrome tidak menjawab lewat pipa')
            chunk = os.read(self.r, 1 << 20)
            if not chunk:
                raise ConnectionError('sambungan ke Chrome putus')
            self.buf += chunk
        m, self.buf = self.buf.split(b'\0', 1)
        return m.decode()


class WS(CDP):
    """Klien websocket sederhana untuk berbicara dengan Chrome DevTools Protocol."""

    def __init__(self, url):
        host, rest = url[len('ws://'):].split('/', 1)
        h, p = host.split(':')
        self.s = socket.create_connection((h, int(p)), timeout=120)
        key = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall((f'GET /{rest} HTTP/1.1\r\nHost: {host}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
                        f'Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n').encode())
        buf = b''
        while b'\r\n\r\n' not in buf:
            buf += self.s.recv(4096)
        self.buf = buf.split(b'\r\n\r\n', 1)[1]
        self.id = 0
        self.errors = []   # galat halaman dari Runtime.exceptionThrown, termasuk SyntaxError di skrip inline

    def _read(self, n):
        while len(self.buf) < n:
            chunk = self.s.recv(1 << 20)
            if not chunk:
                raise ConnectionError('sambungan ke Chrome putus')
            self.buf += chunk
        d, self.buf = self.buf[:n], self.buf[n:]
        return d

    def send(self, text):
        data = text.encode()
        hdr = bytearray([0x81])
        n = len(data)
        if n < 126:
            hdr.append(0x80 | n)
        elif n < 65536:
            hdr.append(0x80 | 126); hdr += struct.pack('>H', n)
        else:
            hdr.append(0x80 | 127); hdr += struct.pack('>Q', n)
        mask = os.urandom(4)
        self.s.sendall(bytes(hdr) + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))

    def recv(self):
        msg = b''
        while True:
            b1, b2 = self._read(2)
            n = b2 & 0x7f
            if n == 126:
                n = struct.unpack('>H', self._read(2))[0]
            elif n == 127:
                n = struct.unpack('>Q', self._read(8))[0]
            payload = self._read(n)
            if (b1 & 0x0f) in (0x0, 0x1, 0x2):
                msg += payload
                if b1 & 0x80:
                    return msg.decode()


def evaluate(ws, expr):
    r = ws.call('Runtime.evaluate', expression=expr, awaitPromise=True, returnByValue=True)
    if r.get('exceptionDetails'):
        raise RuntimeError('halaman mengalami error: ' + json.dumps(r['exceptionDetails'])[:400])
    return r.get('result', {}).get('value')


def free_port():
    s = socket.socket()
    s.bind(('127.0.0.1', 0))
    p = s.getsockname()[1]
    s.close()
    return p


def flag_chrome(prof):
    args = [find_chrome(), '--headless=new', f'--user-data-dir={prof}', '--hide-scrollbars', '--force-device-scale-factor=1',
            '--allow-file-access-from-files', '--autoplay-policy=no-user-gesture-required',
            '--mute-audio', '--enable-webgl', '--ignore-gpu-blocklist', '--disable-dev-shm-usage']
    if hasattr(os, 'geteuid') and os.geteuid() == 0:   # Chrome sebagai root (kontainer) menolak jalan tanpa ini
        args.append('--no-sandbox')
    args += ['--host-resolver-rules=MAP proyek.sulap 127.0.0.1', '--proxy-bypass-list=proyek.sulap;127.0.0.1;localhost']
    if GL_LUNAK:
        args += FLAG_GL_LUNAK
    return args + os.environ.get('CHROME_FLAGS', '').split()


def ekor(path, n=6):
    try:
        return ' | '.join(l.strip() for l in open(path, encoding='utf-8', errors='replace').read().splitlines()[-n:] if l.strip())
    except OSError:
        return ''


class Chrome:
    """Satu Chrome headless dengan port dan profil sementara sendiri, sehingga render boleh berjalan paralel."""

    def __init__(self, port=0):
        self.prof = tempfile.mkdtemp(prefix='sm-render-')
        self.pipa = SANDBOX
        self.log = os.path.join(self.prof, 'chrome-stderr.txt')
        err = open(self.log, 'wb')
        args = flag_chrome(self.prof)
        if self.pipa:   # DevTools lewat pipa: Chrome MEMBACA perintah dari fd 3 dan MENULIS jawaban ke fd 4
            r_in, w_in = os.pipe()
            r_out, w_out = os.pipe()

            def siapkan_fd():
                a, b = os.dup(r_in), os.dup(w_out)   # salinan dulu, supaya dup2 ke 3/4 tidak saling menimpa
                os.dup2(a, 3); os.dup2(b, 4)
                os.set_inheritable(3, True); os.set_inheritable(4, True)
            self.proc = subprocess.Popen(args + ['--remote-debugging-pipe', 'about:blank'], stdout=subprocess.DEVNULL, stderr=err,
                                         close_fds=False, preexec_fn=siapkan_fd)
            os.close(r_in); os.close(w_out)
            self.ws = Pipa(r_out, w_in)
            try:
                tabs = [t for t in self.ws.call('Target.getTargets')['targetInfos'] if t['type'] == 'page']
            except (ConnectionError, OSError) as e:
                self.close()
                raise TimeoutError(f'Chrome lewat pipa tidak menjawab ({e}); stderr Chrome: {ekor(self.log)}')
            tid = tabs[0]['targetId'] if tabs else self.ws.call('Target.createTarget', url='about:blank')['targetId']
            self.ws.sid = self.ws.call('Target.attachToTarget', targetId=tid, flatten=True)['sessionId']
        else:
            self.port = port or free_port()
            self.proc = subprocess.Popen(args + [f'--remote-debugging-port={self.port}', 'about:blank'],
                                         stdout=subprocess.DEVNULL, stderr=err)
            page = None
            for _ in range(int(TUNGGU_CHROME * 5)):
                try:
                    tabs = json.load(TANPA_PROKSI.open(f'http://127.0.0.1:{self.port}/json', timeout=5))
                    page = next(t for t in tabs if t.get('type') == 'page')
                    break
                except Exception:
                    if self.proc.poll() is not None:
                        break
                    time.sleep(.2)
            if not page:
                self.close()
                raise TimeoutError(f'Chrome tidak memberi respons di port {self.port} (exit {self.proc.returncode}); '
                                   f'stderr Chrome: {ekor(self.log)}')
            self.ws = WS(page['webSocketDebuggerUrl'])
        self.ws.call('Page.enable')
        self.ws.call('Runtime.enable')

    def size(self, w, h):
        self.ws.call('Emulation.setDeviceMetricsOverride', width=w, height=h, deviceScaleFactor=1, mobile=False)

    def load(self, url, w, h):
        """Viewport diset, halaman dimuat dengan metode pertama yang jalan (masing-masing berbatas waktu), lalu info halaman."""
        global METODE
        self.size(w, h)
        sp = urllib.parse.urlsplit(url)
        f = pathlib.Path(urllib.request.url2pathname(sp.path))
        if re.search(r"THREE|WebGLRenderer|getContext\(\s*['\"]webgl", f.read_text(encoding='utf-8', errors='replace')) \
                and not evaluate(self.ws, CEK_WEBGL):
            raise TanpaWebGL()
        semua = ['asal', 'sisip', 'http'] if self.pipa else ['file', 'asal', 'sisip', 'http']
        if blokir_semua_url():
            if METODE != 'sisip':
                print('   ! kebijakan Chromium memblokir semua URL (URLBlocklist "*"): halaman dimuat dengan metode sisip')
            semua = ['sisip']
        urutan = ([METODE] if METODE in semua else []) + [m for m in semua if m != METODE]
        catatan = []
        for m in urutan:
            ok, ket = self.muat(m, f, sp.query, 25)
            if ok:
                METODE = m
                break
            catatan.append(f'{m}: {ket}')
            print(f'   ! metode muat "{m}" gagal: {ket}', flush=True)
        else:
            sys.exit('Halaman tidak bisa dimuat dengan metode apa pun -> ' + ' | '.join(catatan) +
                     '. Jalankan render_mp4.py --diagnosa muat <proyek> dan sampaikan hasilnya.')
        evaluate(self.ws, 'document.fonts.ready.then(()=>1)')
        return json.loads(evaluate(self.ws, 'JSON.stringify({d:OPENER.DURATION,w:OPENER.W||1920,h:OPENER.H||1080,'
                                              'a:window.AUDIO_PLAN||null})'))

    def muat(self, m, f, q, batas):
        """Satu metode muat: file (file://), asal (asal semu + Fetch), sisip (HTML disisipkan lewat setDocumentContent),
        http (server lokal lewat nama proyek.sulap). Hasil (berhasil?, keterangan)."""
        self.ws.errors.clear()
        tanya = '?' + q if q else ''
        if m == 'file':
            url = f.resolve().as_uri() + tanya
        elif m == 'asal':
            if not self.ws.akar:
                self.ws.call('Fetch.enable', patterns=[{'urlPattern': ASAL + '*', 'requestStage': 'Request'}])
            self.ws.akar = f.parent.resolve()
            url = ASAL + urllib.parse.quote(f.name) + tanya
        elif m == 'http':
            if not Server.aktif or Server.aktif.akar != f.parent.resolve():
                Server.aktif = Server(f.parent.resolve())
            url = f'http://proyek.sulap:{Server.aktif.port}/{urllib.parse.quote(f.name)}{tanya}'
        else:
            url = 'about:blank' + tanya
        try:
            nav = self.ws.call('Page.navigate', url=url)
            if nav.get('errorText'):
                return False, f"{nav['errorText']} ({url[:80]})"
            if m == 'sisip':
                fid = self.ws.call('Page.getFrameTree')['frameTree']['frame']['id']
                self.ws.call('Page.setDocumentContent', frameId=fid, html=sisipkan(f))
        except (RuntimeError, OSError) as e:
            return False, f'{e} ({url[:80]})'
        t0, t_err = time.time(), 0
        while time.time() - t0 < batas:
            try:
                if evaluate(self.ws, SIAP):
                    return True, ''
            except RuntimeError:   # konteks halaman sedang berganti saat navigasi
                pass
            if self.ws.errors and not t_err:
                t_err = time.time()
            if t_err and time.time() - t_err > 3:
                return False, 'galat halaman: ' + ' | '.join(self.ws.errors)[:300]
            time.sleep(.1)
        return False, f'tidak siap dalam {batas} dtk ({url[:80]})'

    def close(self):
        if self.pipa and hasattr(self, 'ws'):
            for fd in (self.ws.r, self.ws.w):
                try:
                    os.close(fd)
                except OSError:
                    pass
        try:
            self.proc.terminate()
            self.proc.wait(5)
        except Exception:
            pass
        shutil.rmtree(self.prof, ignore_errors=True)


def open_page(port, url, tegak):
    global SANDBOX, GL_LUNAK
    try:
        ch = Chrome(port)
    except TimeoutError as e:
        if os.name != 'posix' or SANDBOX:
            sys.exit(f'{e}. Ulangi, pilih port lain dengan --port, atau jalankan --diagnosa.')
        print(f'   ! {e}\n   ! pindah ke mode sandbox (DevTools lewat pipa, berkas dari folder proyek)')
        SANDBOX = True
        ch = Chrome(port)
    w, h = (1080, 1920) if tegak else (1920, 1080)
    try:
        info = ch.load(url, w, h)
    except TanpaWebGL:
        ch.close()
        if GL_LUNAK or os.name != 'posix':
            sys.exit('WebGL tidak tersedia di komputer ini, jadi gaya 3D (three.js/WebGL) tidak bisa dirender di sini. '
                     'Sampaikan ke user apa adanya; jangan menggantinya diam-diam dengan versi 2D. (Rincian: --diagnosa)')
        print('   ! WebGL tidak tersedia: dicoba lagi dengan SwiftShader (WebGL perangkat lunak)')
        GL_LUNAK = True
        return open_page(port, url, tegak)
    if (int(info['w']), int(info['h'])) != (w, h):   # ukuran halaman lain: muat ulang pada ukurannya sendiri
        info = ch.load(url, int(info['w']), int(info['h']))
    time.sleep(.6)
    return ch, info


def diagnosa_muat(proyek):
    """Cetak kebijakan Chromium terpasang, lalu coba tiap metode muat (sisip ±30 dtk, lainnya ±12 dtk); < ±100 dtk."""
    global SANDBOX
    for g, j in kebijakan_chromium().items():
        print(f'kebijakan {g}:', {k: v for k, v in j.items() if 'URL' in k or 'File' in k or 'Local' in k} or list(j)[:12])
    semua_diblok = blokir_semua_url()
    if semua_diblok:
        print('KESIMPULAN: URLBlocklist "*" -> file, asal, dan http pasti ditolak; render otomatis memakai metode sisip.')
    f = pathlib.Path(proyek, 'index.html')
    if not f.exists():
        sys.exit(f'{f} tidak ada')
    for pipa in ([False, True] if os.name == 'posix' else [False]):
        hidup = False
        for m in (['sisip'] if semua_diblok else ['file', 'asal', 'sisip', 'http']):
            if time.time() - MULAI > 85:
                print('(dihentikan supaya selesai di bawah ±100 dtk)')
                return
            SANDBOX = pipa
            try:
                ch = Chrome(0)
                hidup = True
            except Exception as e:
                print(f"[{'pipa' if pipa else 'port'}] {m}: Chrome gagal ({e})")
                break
            try:
                ch.size(1920, 1080)
                ok, ket = ch.muat(m, f, 'clean=1', 30 if m == 'sisip' else 12)
                print(f"[{'pipa' if pipa else 'port'}] {m}: {'BERHASIL, OPENER.ready' if ok else 'GAGAL'} {ket}")
            except Exception as e:
                print(f"[{'pipa' if pipa else 'port'}] {m}: GAGAL ({e})")
            finally:
                ch.close()
        if hidup:   # pipa hanya dicoba bila port tidak hidup
            return


def diagnosa(mode='semua'):
    """Satu kali jalan (< ±100 dtk): coba varian flag Chrome, cetak DevTools hidup/tidak, WebGL, exit code, ekor stderr."""
    global SANDBOX, GL_LUNAK, TUNGGU_CHROME
    TUNGGU_CHROME = 8
    print('Chrome:', find_chrome(), '| OS:', platform.platform(), '| root:', hasattr(os, 'geteuid') and os.geteuid() == 0)
    print('proxy env:', {k: v for k, v in os.environ.items() if 'proxy' in k.lower()} or 'tidak ada')
    varian = [('dasar', []), ('SwiftShader (bawaan skrip)', FLAG_GL_LUNAK),
              ('angle=swiftshader saja', ['--use-angle=swiftshader', '--enable-unsafe-swiftshader']),
              ('swiftshader-webgl', ['--use-gl=angle', '--use-angle=swiftshader-webgl', '--enable-unsafe-swiftshader']),
              ('SwiftShader + in-process-gpu', FLAG_GL_LUNAK + ['--in-process-gpu']),
              ('use-gl=swiftshader (lama)', ['--use-gl=swiftshader', '--enable-unsafe-swiftshader']),
              ('tanpa Vulkan', ['--ozone-platform=headless', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
                                '--disable-vulkan', '--disable-features=Vulkan'])]
    tampil = os.environ.get('CHROME_FLAGS', '')
    urutan = ([True] if os.name == 'posix' else []) + ([] if mode == 'pipa' else [False])   # pipa didahulukan
    for pipa in urutan:
        for nama, flag in varian if not pipa else varian[:2]:
            if time.time() - MULAI > 90:
                print('(dihentikan supaya selesai di bawah ±100 dtk; sisa varian tidak dicoba)')
                break
            os.environ['CHROME_FLAGS'] = ' '.join(flag + tampil.split())
            SANDBOX, GL_LUNAK = pipa, False
            mode = 'pipa' if pipa else 'port'
            try:
                ch = Chrome(0)
            except Exception as e:
                print(f'[{mode}] {nama} {flag}: DevTools MATI | {e}')
                continue
            try:
                gl = evaluate(ch.ws, CEK_WEBGL)
                print(f"[{mode}] {nama} {flag}: DevTools hidup | WebGL {'YA (' + gl + ')' if gl else 'TIDAK'} | stderr: {ekor(ch.log, 3)[:300]}")
            except Exception as e:
                print(f'[{mode}] {nama}: DevTools hidup, evaluasi gagal: {e}')
            finally:
                ch.close()
    os.environ['CHROME_FLAGS'] = tampil
    print('Varian yang WebGL-nya YA bisa dipakai tanpa ubah skrip: CHROME_FLAGS="<flag varian itu>" python3 render_mp4.py ...')


def render_segment(ch, a, b, fps, W, H, path, ffmpeg, lapor, crf=17, mulai=0.0, skala=1):
    enc = subprocess.Popen([ffmpeg, '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(fps), '-c:v', 'mjpeg',
                            '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', str(crf), '-pix_fmt', 'yuv420p',
                            '-f', 'mp4', path], stdin=subprocess.PIPE)
    seek = ('(async()=>{const O=window.OPENER;await (O.seekFrame?O.seekFrame(%s):O.seek(%s));'
            'await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return 1})()')
    try:
        for i in range(a, b):
            t = f'{mulai + i / fps:.5f}'
            evaluate(ch.ws, seek % (t, t))
            shot = ch.ws.call('Page.captureScreenshot', format='jpeg', quality=95,
                              clip={'x': 0, 'y': 0, 'width': W, 'height': H, 'scale': skala})
            enc.stdin.write(base64.b64decode(shot['data']))
            lapor(i + 1)
    finally:
        enc.stdin.close()
        if enc.wait():
            raise OSError('ffmpeg gagal menulis segmen')


def render_cicil(html, fps, until, silent_path, work, ffmpeg, port, tegak, crf, mulai, skala, batas):
    """Render dicicil: tiap frame disimpan sebagai JPEG di work/frame, perintah berhenti rapi sebelum `batas` detik, dan
    perintah yang sama melanjutkan dari frame terakhir. Panggilan terakhir menyatukan frame + audio. None = belum selesai."""
    url = pathlib.Path(html).resolve().as_uri() + '?clean=1' + ('&r=916' if tegak else '')
    st = os.stat(html)
    key = {'html': [st.st_size, st.st_mtime_ns], 'url': url, 'fps': fps, 'sampai': until, 'dari': mulai, 'skala': skala, 'cicil': 1}
    kf, fdir = os.path.join(work, 'cicil.json'), os.path.join(work, 'frame')
    simpan = json.load(open(kf, encoding='utf-8')) if os.path.exists(kf) else None
    if simpan and simpan['key'] != key:
        shutil.rmtree(work, ignore_errors=True)   # halaman atau setelan berubah: mulai dari awal
        simpan = None
    global METODE
    info, ch = (simpan or {}).get('info'), None
    METODE = METODE or (simpan or {}).get('metode')
    n, ada = 0, 0

    def belum(n_ada, n, tahap):
        print(f'   BELUM SELESAI ({tahap}: {n_ada}/{n} frame). Lanjutkan dengan menjalankan lagi perintah yang sama.')

    def alarm(*_):
        raise BatasWaktu()
    if hasattr(signal, 'setitimer'):   # pengaman: tahap apa pun (muat halaman, Chrome macet) berhenti sebelum batas
        signal.signal(signal.SIGALRM, alarm)
        signal.setitimer(signal.ITIMER_REAL, max(3, batas - (time.time() - MULAI) - 4))
    try:
        if info is None:
            ch, info = open_page(port, url, tegak)
        W, H, dur = int(info['w']), int(info['h']), float(info['d'])
        dur = min(dur, until) if until else dur
        n = int(round((dur - mulai) * fps))
        os.makedirs(fdir, exist_ok=True)
        json.dump({'key': key, 'info': info, 'metode': METODE}, open(kf, 'w', encoding='utf-8'))
        nama = [os.path.join(fdir, f'f{i:05d}.jpg') for i in range(n)]
        ada = sum(os.path.exists(x) for x in nama)
        print(f'[1/3] merender dicicil {n} frame · {round(W * skala)}×{round(H * skala)} · {fps} fps · {dur - mulai:.1f} detik · {ada} frame sudah jadi')
        seek = ('(async()=>{const O=window.OPENER;await (O.seekFrame?O.seekFrame(%s):O.seek(%s));'
                'await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return 1})()')
        for i, f in enumerate(nama):
            if os.path.exists(f):
                continue
            if time.time() - MULAI > batas - 12:
                belum(ada, n, 'frame')
                return None
            if ch is None:
                ch, info = open_page(port, url, tegak)
                json.dump({'key': key, 'info': info, 'metode': METODE}, open(kf, 'w', encoding='utf-8'))
            t = f'{mulai + i / fps:.5f}'
            evaluate(ch.ws, seek % (t, t))
            shot = ch.ws.call('Page.captureScreenshot', format='jpeg', quality=95,
                              clip={'x': 0, 'y': 0, 'width': W, 'height': H, 'scale': skala})
            with open(f + '.tmp', 'wb') as o:
                o.write(base64.b64decode(shot['data']))
            os.replace(f + '.tmp', f)
            ada += 1
    except BatasWaktu:
        belum(ada, n, 'batas waktu' + ('' if ada or info else ', halaman belum termuat'))
        return None
    finally:
        if hasattr(signal, 'setitimer'):
            signal.setitimer(signal.ITIMER_REAL, 0)
        if ch:
            ch.close()
    if time.time() - MULAI > batas - max(25, n / 60):   # sisa waktu kurang untuk menyatukan: panggilan berikutnya
        belum(n, n, 'tinggal menyatukan')
        return None
    subprocess.run([ffmpeg, '-y', '-loglevel', 'error', '-framerate', str(fps), '-i', os.path.join(fdir, 'f%05d.jpg'),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', str(crf), '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
                    silent_path], check=True)
    shutil.rmtree(work, ignore_errors=True)
    return dur, info.get('a')


def render_frames(html, fps, until, silent_path, work, ffmpeg, port, tegak, crf=17, mulai=0.0, skala=1):
    url = pathlib.Path(html).resolve().as_uri() + '?clean=1' + ('&r=916' if tegak else '')
    ch, info = open_page(port, url, tegak)
    try:
        W, H = int(info['w']), int(info['h'])
        if tegak and H < W:
            print(f'   ! halaman tetap {W}×{H}: halaman ini tidak membaca ?r=916; tulis const TEGAK=true di salinannya')
        dur = float(info['d'])
        if until:
            dur = min(dur, until)
        nframes = int(round((dur - mulai) * fps))
        st = os.stat(html)
        key = {'html': [st.st_size, st.st_mtime_ns], 'url': url, 'fps': fps, 'n': nframes, 'w': W, 'h': H, 'crf': crf, 'dari': mulai, 'skala': skala}
        kf = os.path.join(work, 'info.json')
        if os.path.exists(kf) and json.load(open(kf, encoding='utf-8')) != key:
            shutil.rmtree(work, ignore_errors=True)   # halaman atau setelan berubah: mulai dari awal
        os.makedirs(work, exist_ok=True)
        json.dump(key, open(kf, 'w', encoding='utf-8'))
        seg = fps * SEG_DTK
        segs = [os.path.join(work, f'seg{k:04d}.mp4') for k in range(math.ceil(nframes / seg))]
        done = sum(os.path.exists(x) for x in segs)
        print(f'[1/3] merender {nframes} frame · {round(W * skala)}×{round(H * skala)} · {fps} fps · {dur - mulai:.1f} detik' + (f' (mulai {mulai:g})' if mulai else '')
              + (f' · {done} dari {len(segs)} segmen sudah jadi, dilanjutkan' if done else ''))
        todo = sum(min(nframes, (k + 1) * seg) - k * seg for k, x in enumerate(segs) if not os.path.exists(x))
        t0, made = time.time(), 0

        def lapor(i):   # tiap 5 detik video: perkiraan sisa waktu
            n = made + i - a
            if i % (fps * 5) == 0 and 0 < n < todo:
                print(f'   {i}/{nframes} frame · kira-kira {(time.time() - t0) / n * (todo - n):.0f} detik lagi')
        for k, path in enumerate(segs):
            if os.path.exists(path):
                continue
            a, b = k * seg, min(nframes, (k + 1) * seg)
            for coba in range(3):
                try:
                    render_segment(ch, a, b, fps, W, H, path + '.tmp', ffmpeg, lapor, crf, mulai, skala)
                    os.replace(path + '.tmp', path)
                    break
                except (ConnectionError, OSError) as e:
                    if coba == 2:
                        raise
                    print(f'   ! Chrome terputus ({e}); dibuka ulang, segmen {k + 1} diulang', flush=True)
                    ch.close()
                    ch, info = open_page(port, url, tegak)
            made += b - a
        lst = os.path.join(work, 'daftar.txt')
        with open(lst, 'w', encoding='utf-8') as f:
            f.writelines("file '%s'\n" % pathlib.Path(x).as_posix() for x in segs)
        subprocess.run([ffmpeg, '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy',
                        '-movflags', '+faststart', silent_path], check=True)
        shutil.rmtree(work, ignore_errors=True)
        return dur, info.get('a')
    finally:
        ch.close()


def ukur(path, ffmpeg, af=None):
    """(durasi dtk, puncak sejati dBTP | None) dari ffmpeg; af='ebur128=peak=true' untuk puncak."""
    cmd = [ffmpeg, '-hide_banner', '-nostats', '-i', path] + (['-af', af, '-f', 'null', '-'] if af else [])
    e = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace').stderr
    m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', e)
    tp = re.findall(r'Peak:\s+(-?[\d.]+|-inf) dBFS', e)
    return (int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]) if m else None,
            float(tp[-1]) if tp and tp[-1] != '-inf' else None)


def cek_tutup(proj, plan, dur, ffmpeg, batas=-6.0):
    """Peringatan efek yang menutup VO (satu cara ukur skill, suara-elevenlabs.md §5): tiap jalur diberi pembobotan mirip K
    (highpass 60 Hz + treble +4 dB di 1,5 kHz) di 16 kHz, yaitu pita bicara (energi di atas 8 kHz hampir tidak menutup
    ucapan), lalu energi jendela 200 ms (langkah 50 ms). Per efek: jumlah energi efek dibagi jumlah energi VO di jendela saat
    keduanya berbunyi (efek > -45 dB, VO > -40 dB). Bersamaan >= .3 dtk: di atas batas -6 dB = menutup; .1-.3 dtk: bila
    lebih keras dari VO."""
    SR, WIN, HOP, cache = 16000, 3200, 800, {}
    def baca(src):
        if src not in cache:
            r = subprocess.run([ffmpeg, '-nostdin', '-loglevel', 'error', '-i', os.path.join(proj, src), '-af',
                                'highpass=f=60,treble=g=4:f=1500', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
            a = array.array('f'); a.frombytes(r.stdout[:len(r.stdout) // 4 * 4]); cache[src] = a
        return cache[src]
    vo = [e for e in plan.get('vo') or [] if os.path.exists(os.path.join(proj, e['src']))]
    if not vo:
        return
    N = int(dur * SR) + WIN
    V = array.array('d', bytes(8 * N))
    for e in vo:
        a, o, v = baca(e['src']), int(float(e.get('at', 0)) * SR), float(e.get('vol', 1))
        for k in range(min(len(a), N - o)): V[o + k] += a[k] * v
    cv = list(itertools.accumulate((x * x for x in V), initial=0.0))
    for e in plan.get('sfx') or []:
        if not os.path.exists(os.path.join(proj, e['src'])):
            continue
        a, o, v = baca(e['src']), int(float(e.get('at', 0)) * SR), float(e.get('vol', .5))
        a = a[int(float(e.get('dari', 0)) * SR):][:int(float(e['panjang']) * SR) if e.get('panjang') else None]
        cs = list(itertools.accumulate((x * x * v * v for x in a), initial=0.0))
        es = ev = 0.0; n = 0
        for k0 in range(max(0, (o - WIN) // HOP * HOP), min(N - WIN, o + len(a)), HOP):   # grid jendela waktu yang sama untuk semua efek
            j0, j1 = min(max(0, k0 - o), len(a)), min(max(0, k0 + WIN - o), len(a))
            e_s = (cs[j1] - cs[j0]) / WIN; e_v = (cv[k0 + WIN] - cv[k0]) / WIN
            if e_s < 3e-5 or e_v < 1e-4: continue
            es += e_s; ev += e_v; n += 1
        lama = n * HOP / SR
        if n and lama >= .1:
            d = 10 * math.log10(es / ev)
            if (lama >= .3 and d > batas) or d > 0:
                print(f'   ! efek {e["src"]} di {float(e.get("at", 0)):.2f} dtk menutup VO: {d:+.1f} dB dari VO selama {lama:.1f} dtk'
                      f' (patokan <= {batas:+.0f} dB); turunkan vol-nya')


def mix_audio(proj, plan, dur, out_m4a, ffmpeg, mulai=0.0):
    inputs, filters, labels = [], [], []
    pakai = {}                       # VO/SFX: satu input per berkas, dipakai ulang lewat asplit (perintah tetap pendek)

    def ada(src):
        path = os.path.join(proj, src)
        if not os.path.exists(path):
            print(f'   ! file audio tidak ada, dilewati: {src}')
            return None
        return path

    def add(src, at, vol, extra='', loop=False):
        path = ada(src)
        if not path:
            return
        k = inputs.count('-i')
        if loop:
            inputs.extend(['-stream_loop', '-1'])
        inputs.extend(['-i', path])
        ms = int(round(max(0.0, float(at)) * 1000))
        filters.append(f'[{k}:a]aresample=44100,aformat=channel_layouts=stereo{extra},volume={vol},adelay={ms}|{ms}[a{len(labels)}]')
        labels.append(f'[a{len(labels)}]')

    for e, bawaan in [(x, 1) for x in plan.get('vo') or []] + [(x, .5) for x in plan.get('sfx') or []]:
        if float(e.get('at', 0)) < dur:
            path = ada(e['src'])
            if path:
                pakai.setdefault(path, []).append((e.get('vol', bawaan), int(round(max(0.0, float(e.get('at', 0))) * 1000)),
                                                   float(e.get('dari', 0)), e.get('panjang'), float(e.get('pudar', 0))))
    for path, guna in pakai.items():
        k = inputs.count('-i')
        inputs.extend(['-i', path])
        f = f'[{k}:a]aresample=44100,aformat=channel_layouts=stereo'
        filters.append(f + (f',asplit={len(guna)}' + ''.join(f'[s{k}_{j}]' for j in range(len(guna))) if len(guna) > 1 else f'[s{k}_0]'))
        for j, (vol, ms, dari, panjang, pd) in enumerate(guna):   # potong & pudar per entri: dari, panjang, pudar (detik)
            potong = (f'atrim=start={dari}' + (f':duration={panjang}' if panjang else '') + ',asetpts=PTS-STARTPTS,') if dari or panjang else ''
            pudar = f'afade=t=out:st={max(0, float(panjang) - pd):.3f}:d={pd},' if pd and panjang else ''
            filters.append(f'[s{k}_{j}]{potong}{pudar}volume={vol},adelay={ms}|{ms}[a{len(labels)}]')
            labels.append(f'[a{len(labels)}]')
    mus = plan.get('music')
    if mus and ada(mus['src']):
        md = ukur(os.path.join(proj, mus['src']), ffmpeg)[0]
        if md and md < dur - .05 and not mus.get('loop'):
            print(f'   ! musik {md:.1f} dtk lebih pendek dari video {dur:.1f} dtk: sisanya tanpa musik. Buat musik sepanjang video'
                  f' + 1 dtk, atau tulis loop:true bila musiknya memang bisa diulang.')
        pd = float(mus.get('pudar', 1.8))          # pudar akhir; 0 = tanpa pudar (pukulan akhir tetap utuh)
        add(mus['src'], 0, mus.get('vol', .15),
            f',atrim=0:{dur:.2f}' + (f',afade=t=out:st={max(0, dur - pd - .2):.2f}:d={pd}' if pd > 0 else ''), loop=bool(mus.get('loop')))
    for lp in plan.get('loops') or []:   # suara suasana yang diulang pada rentang tertentu: {src, from, to, vol}
        a, b = float(lp['from']), min(float(lp['to']), dur)
        if b > a:
            add(lp['src'], a, lp.get('vol', .4), f',atrim=0:{b - a:.2f},asetpts=N/SR/TB,afade=t=in:d=0.5,'
                                                   f'afade=t=out:st={max(0, b - a - .7):.2f}:d=0.7', loop=True)
    if not labels:
        return False
    if plan.get('sfx'):
        cek_tutup(proj, plan, dur, ffmpeg)
    fc = (';'.join(filters) + ';' + ''.join(labels) +
          f'amix=inputs={len(labels)}:normalize=0:dropout_transition=0,apad=whole_dur={dur:.3f},atrim={mulai:.3f}:{dur:.3f},'
          f'asetpts=N/SR/TB[mix]')
    raw = out_m4a + '.wav'
    subprocess.run([ffmpeg, '-y', '-loglevel', 'error', *inputs, '-filter_complex', fc, '-map', '[mix]', '-c:a', 'pcm_s16le', raw],
                   check=True)
    turun = 0.0
    for _ in range(3):                             # loudnorm satu lintasan bisa melewati TP; ukur lalu turunkan bila perlu
        subprocess.run([ffmpeg, '-y', '-loglevel', 'error', '-i', raw, '-af', f'loudnorm=I=-15:TP=-1.5:LRA=11,volume={-turun:.2f}dB,apad=whole_dur={dur - mulai:.3f},atrim=0:{dur - mulai:.3f}',
                        '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', out_m4a], check=True)
        tp = ukur(out_m4a, ffmpeg, 'ebur128=peak=true')[1]
        if tp is None or tp <= -1.0:
            break
        turun += tp + 1.5
        print(f'   puncak sejati {tp:+.1f} dBTP, diturunkan {turun:.1f} dB')
    os.remove(raw)
    return True


def main():
    sys.stdout.reconfigure(line_buffering=True, errors='replace')
    ap = argparse.ArgumentParser(description='Ekspor proyek Sulap Motion menjadi MP4 lengkap dengan audio.')
    ap.add_argument('proyek', nargs='?', default='.', help='folder yang memuat index.html (bawaan: folder aktif)')
    ap.add_argument('--fps', type=int, default=30)
    ap.add_argument('--sampai', type=float, default=0, help='hanya merender N detik pertama (uji cepat)')
    ap.add_argument('--out', default='', help='nama file MP4 (bawaan: nama folder proyek)')
    ap.add_argument('--html', default='index.html')
    ap.add_argument('--tanpa-audio', action='store_true')
    ap.add_argument('--tegak', action='store_true', help='versi 9:16: halaman dibuka dengan ?r=916')
    ap.add_argument('--port', type=int, default=0, help='port DevTools Chrome (bawaan: port bebas otomatis)')
    ap.add_argument('--dari', type=float, default=0, help='mulai dari detik ini (dengan --sampai: rentang)')
    ap.add_argument('--crf', type=int, default=0, help='kualitas x264 (bawaan 17, atau 23 dengan --hemat; 20–23 untuk berkas lebih kecil)')
    ap.add_argument('--hemat', action='store_true', help='keluaran 720p (sisi pendek 720 px) + crf 23, untuk HP dan lampiran chat')
    ap.add_argument('--padu-ulang', action='store_true', help='padukan ulang audio ke MP4 yang sudah ada, tanpa render frame')
    ap.add_argument('--diagnosa', nargs='?', const='semua', help='cek Chrome di komputer ini (varian flag, DevTools, WebGL), tanpa render; --diagnosa pipa = varian pipa saja')
    ap.add_argument('--batas-detik', type=float, default=0, help='berhenti rapi sebelum N detik dan lanjutkan dengan perintah yang sama (alat yang membatasi lama satu perintah)')
    ap.add_argument('--cicil', action='store_true', help='sama dengan --batas-detik 100')
    ap.add_argument('--sandbox', action='store_true', help='langsung mode sandbox (Linux/Mac): Chrome lewat pipa, tanpa port lokal dan file://')
    a = ap.parse_args()
    global SANDBOX, TUNGGU_CHROME
    SANDBOX = a.sandbox and os.name == 'posix'
    if a.diagnosa == 'muat':
        TUNGGU_CHROME = 8
        return diagnosa_muat(os.path.abspath(a.proyek))
    if a.diagnosa:
        return diagnosa(a.diagnosa)
    batas = a.batas_detik or (100 if a.cicil else 0)

    proj = os.path.abspath(a.proyek)
    html = os.path.join(proj, a.html)
    if not os.path.exists(html):
        sys.exit(f'{a.html} tidak ditemukan di {proj}')
    ffmpeg = find_ffmpeg()
    out = a.out or (os.path.basename(proj.rstrip(os.sep)) + ('-cek' if a.sampai or a.dari else '') + '.mp4')
    out = out if os.path.isabs(out) else os.path.join(proj, out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    stem = os.path.splitext(os.path.basename(out))[0]
    silent = os.path.join(proj, f'.{stem}-silent.mp4')
    mix = os.path.join(proj, f'.{stem}-mix.m4a')

    try:
        if a.padu_ulang:                           # hanya audio: video diambil dari MP4 yang sudah ada
            if not os.path.exists(out):
                sys.exit(f'{out} belum ada: render dulu tanpa --padu-ulang')
            url = pathlib.Path(html).resolve().as_uri() + '?clean=1' + ('&r=916' if a.tegak else '')
            ch, info = open_page(a.port, url, a.tegak); ch.close()
            dur, plan = min(float(info['d']), a.sampai or 1e9), info.get('a')
            subprocess.run([ffmpeg, '-y', '-loglevel', 'error', '-i', out, '-map', '0:v', '-c', 'copy', silent], check=True)
            print('[1/3] frame tidak dirender ulang (--padu-ulang)')
        elif batas:
            hasil = render_cicil(html, a.fps, a.sampai, silent, os.path.join(proj, f'.render-{stem}'), ffmpeg, a.port,
                                 a.tegak, a.crf or (23 if a.hemat else 17), a.dari, 720 / 1080 if a.hemat else 1, batas)
            if not hasil:
                sys.exit(3)
            dur, plan = hasil
        else:
            dur, plan = render_frames(html, a.fps, a.sampai, silent, os.path.join(proj, f'.render-{stem}'), ffmpeg, a.port,
                                      a.tegak, a.crf or (23 if a.hemat else 17), a.dari, 720 / 1080 if a.hemat else 1)
    except KeyboardInterrupt:
        sys.exit('\nDihentikan. Jalankan perintah yang sama lagi untuk melanjutkan dari segmen terakhir yang jadi.')

    print('[2/3] memadukan audio')
    has_audio = False
    if plan and not a.tanpa_audio:
        has_audio = mix_audio(proj, plan, dur, mix, ffmpeg, a.dari)
    if not has_audio:
        print('   (tidak ada audio)')

    print('[3/3] menyatukan video + audio')
    if has_audio:
        subprocess.run([ffmpeg, '-y', '-loglevel', 'error', '-i', silent, '-i', mix, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                        '-c:a', 'copy', '-t', f'{dur - a.dari:.3f}', '-movflags', '+faststart', out], check=True)
        os.remove(mix)
        os.remove(silent)
    else:
        shutil.move(silent, out)
    nf = int(round((dur - a.dari) * a.fps))
    e = subprocess.run([ffmpeg, '-hide_banner', '-i', out, '-map', '0:v', '-c', 'copy', '-f', 'null', '-'],
                       capture_output=True, text=True, encoding='utf-8', errors='replace').stderr
    hit = re.findall(r'frame=\s*(\d+)', e)
    if hit and int(hit[-1]) != nf:
        print(f'   ! jumlah frame {hit[-1]}, seharusnya {nf}: periksa sebelum dikirim')
    tp = ukur(out, ffmpeg, 'ebur128=peak=true')[1] if has_audio else None
    print('beres ->', out, f'({hit[-1] if hit else "?"} frame' + (f', puncak sejati {tp:+.1f} dBTP)' if tp is not None else ')'))


if __name__ == '__main__':
    main()
