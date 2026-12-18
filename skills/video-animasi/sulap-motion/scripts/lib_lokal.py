#!/usr/bin/env python3
"""Pakai library animasi salinan lokal, tanpa CDN (untuk komputer atau sandbox tanpa internet).

  python3 lib_lokal.py <folder-proyek>/index.html

Menyalin assets/lib/ skill ini ke <folder-proyek>/lib/, lalu mengganti alamat CDN GSAP dan three.js di
index.html dengan lib/... . Font Google tetap dari internet; tanpa internet huruf jatuh ke font cadangan.
Hanya Python bawaan. Halaman tetap dibuka/dirender seperti biasa (render_mp4.py sudah mengizinkan berkas lokal)."""
import pathlib, re, shutil, sys

LIB = pathlib.Path(__file__).resolve().parent.parent / 'assets' / 'lib'
GANTI = {
    'https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js': './lib/gsap.min.js',
    'https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js': './lib/gsap.min.js',
    'https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js': './lib/three.min.js',
    'https://cdn.jsdelivr.net/npm/three@0.161.0/build/three.module.js': './lib/three161/build/three.module.js',
    'https://cdn.jsdelivr.net/npm/three@0.161.0/examples/jsm/': './lib/three161/examples/jsm/',
}

html = pathlib.Path(sys.argv[1]).resolve()
if not LIB.is_dir():
    sys.exit('assets/lib tidak ada di skill ini; pakai versi CDN (butuh internet).')
shutil.copytree(LIB, html.parent / 'lib', dirs_exist_ok=True)
s = html.read_text(encoding='utf-8')
for a, b in GANTI.items():
    s = s.replace(a, b)
html.write_text(s, encoding='utf-8')
sisa = sorted(set(re.findall(r'https://(?!fonts\.(?:googleapis|gstatic)\.com)[^\s"\'<>)]+\.m?js\b', s)))
print('library lokal dipasang di', html.parent / 'lib')
if sisa:
    print('masih dari internet (salin manual atau biarkan bila ada internet):', *sisa, sep='\n  ')
