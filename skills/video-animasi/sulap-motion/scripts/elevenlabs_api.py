#!/usr/bin/env python3
"""Suara ElevenLabs lewat API key, untuk platform tanpa konektor ElevenLabs (ChatGPT, Gemini, Antigravity).

Key dibaca dari env ELEVENLABS_API_KEY, tidak pernah ditulis ke berkas, dicetak, atau disimpan di log.
  ELEVENLABS_API_KEY=... python3 elevenlabs_api.py suara                     # daftar suara: id, nama, label
  ELEVENLABS_API_KEY=... python3 elevenlabs_api.py vo --suara <id> --teks "..." --out assets/audio/vo1.mp3
  ELEVENLABS_API_KEY=... python3 elevenlabs_api.py sfx --teks "quick airy whoosh" --detik 0.8 --out assets/audio/sfx-whoosh.mp3
vo juga menulis assets/audio/vo1.json (waktu per kata, format Scribe {"words":[{text,type,start,end}]}) dari
endpoint with-timestamps, jadi kataScribe() di suara-elevenlabs.md langsung bisa dipakai.
--coba: tampilkan permintaan tanpa mengirimnya (key disamarkan). Hanya Python bawaan."""
import argparse, base64, json, os, pathlib, sys, urllib.error, urllib.request

BASE = 'https://api.elevenlabs.io'  # konten-studio: host dikunci agar API key tidak bisa dialihkan lewat env
MODEL_VO, MODEL_SFX = 'eleven_v4', 'eleven_text_to_sound_v3'   # per Des 2026; ganti lewat --model bila ditolak


def kirim(metode, jalur, data=None, coba=False):
    key = os.environ.get('ELEVENLABS_API_KEY', '')
    if coba:
        print(metode, BASE + jalur, '\n  xi-api-key:', ('(terisi)' if key else '(kosong)'))
        if data is not None:
            print('  body:', json.dumps(data, ensure_ascii=False))
        return None
    if not key:
        sys.exit('ELEVENLABS_API_KEY belum diisi. Minta user menempelkan key-nya di chat, lalu jalankan ulang dengan env itu.')
    req = urllib.request.Request(BASE + jalur, method=metode, data=None if data is None else json.dumps(data).encode(),
                                 headers={'xi-api-key': key, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        pesan = e.read().decode('utf-8', 'replace')[:400].replace(key, '***')
        sys.exit(f'ElevenLabs menolak ({e.code}): {pesan}' + ('\nModel ditolak? Ulangi dengan --model eleven_v3 (VO) atau eleven_text_to_sound_v2 (efek).' if 'model' in pesan.lower() else ''))


def kata_dari_huruf(al):
    """alignment per huruf → format Scribe {"words":[{text,type,start,end}]} (spasi sebagai pemisah)."""
    w, cur, a = [], '', None
    for ch, s, e in zip(al['characters'], al['character_start_times_seconds'], al['character_end_times_seconds']):
        if ch.isspace():
            if cur:
                w.append({'text': cur, 'type': 'word', 'start': a, 'end': z})
            cur = ''
            continue
        if not cur:
            a = s
        cur, z = cur + ch, e
    if cur:
        w.append({'text': cur, 'type': 'word', 'start': a, 'end': z})
    return {'words': w}


def main():
    ap = argparse.ArgumentParser(description='Suara ElevenLabs lewat API key (VO, efek suara, daftar suara).')
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('suara')
    v = sub.add_parser('vo')
    v.add_argument('--suara', required=True, help='voice id')
    v.add_argument('--teks', required=True)
    v.add_argument('--out', required=True)
    v.add_argument('--model', default=MODEL_VO)
    v.add_argument('--stabilitas', type=float, default=.5)
    f = sub.add_parser('sfx')
    f.add_argument('--teks', required=True, help='prompt bahasa Inggris, singkat dan spesifik')
    f.add_argument('--out', required=True)
    f.add_argument('--detik', type=float, help='0,5–30')
    f.add_argument('--pengaruh', type=float, default=.6, help='prompt_influence 0–1')
    f.add_argument('--loop', action='store_true')
    f.add_argument('--model', default=MODEL_SFX)
    for p in (sub.choices['suara'], v, f):
        p.add_argument('--coba', action='store_true', help='tampilkan permintaan tanpa mengirim')
    a = ap.parse_args()

    if a.cmd == 'suara':
        r = kirim('GET', '/v1/voices', coba=a.coba)
        if r:
            for s in json.loads(r)['voices']:
                lb = ', '.join(f'{k}: {x}' for k, x in (s.get('labels') or {}).items())
                print(f"{s['voice_id']}  {s['name']}  {lb}")
        return
    out = pathlib.Path(a.out)
    if a.cmd == 'vo':
        body = {'text': a.teks, 'model_id': a.model, 'voice_settings': {'stability': a.stabilitas, 'similarity_boost': .75}}
        r = kirim('POST', f'/v1/text-to-speech/{a.suara}/with-timestamps?output_format=mp3_44100_128', body, a.coba)
        if r:
            j = json.loads(r)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(base64.b64decode(j['audio_base64']))
            al = j.get('alignment') or j.get('normalized_alignment')
            if al:
                out.with_suffix('.json').write_text(json.dumps(kata_dari_huruf(al), ensure_ascii=False), encoding='utf-8')
            print('tersimpan', out, '+ waktu per kata' if al else '')
    else:
        body = {'text': a.teks, 'prompt_influence': a.pengaruh, 'model_id': a.model}
        if a.detik:
            body['duration_seconds'] = a.detik
        if a.loop:
            body['loop'] = True
        r = kirim('POST', '/v1/sound-generation?output_format=mp3_44100_128', body, a.coba)
        if r:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(r)
            print('tersimpan', out)


if __name__ == '__main__':
    main()
