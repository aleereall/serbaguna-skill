---
name: cloudflare-security-audit-skill
description: "Skill audit keamanan multi-fase dari Cloudflare untuk coding agent (Claude Code/Codex/Antigravity) - petakan arsitektur, kirim hunting agent per kelas bug, verifikasi ulang dengan agent kedua; hanya untuk repo milik sendiri/berizin, jalankan di container."
---

# Cloudflare Security Audit Skill (Multi-Phase Codebase Audit)

Skill audit keamanan *white-box* yang tidak terikat model (*model-independent*) untuk coding agent. Alih-alih review satu kali jalan, skill ini memetakan arsitektur aplikasi, mengirim beberapa *hunting agent* khusus per kelas kerentanan, lalu meminta agent kedua memverifikasi ulang setiap temuan sebelum dilaporkan.

> **Sumber tren X (Okt–Des 2026):**
> - [@jurbed](https://x.com/jurbed/status/2112973191157252103) — Oct 22, 2026 · 615K views · 8,6K likes · 16K bookmarks (rekomendasi skill audit multi-fase lintas harness agent)
> - [@dr_cintas](https://x.com/dr_cintas/status/2131980582489915832) — Dec 13, 2026 · cara pakai 3 langkah + catatan jalankan di sandbox
> - [@iamcodesavan](https://x.com/iamcodesavan/status/2132914240973349237) — Dec 16, 2026 · langkah instalasi dan estimasi waktu/biaya token
>
> **Repo:** https://github.com/cloudflare/security-audit-skill (MIT menurut postingan; cek ulang lisensi & jumlah stars di GitHub sebelum dipakai).

## Batasan Etis (Wajib)
- Hanya untuk **kode milik sendiri**, repo klien dengan izin tertulis, atau program bug bounty yang mengizinkan *source review*.
- Temuan pada proyek pihak ketiga dilaporkan lewat **coordinated disclosure** (SECURITY.md / program resmi), bukan dipublikasikan.
- Skill ini adalah alat audit defensif; jangan dipakai untuk membuat payload eksploitasi terhadap sistem orang lain.

## Prasyarat
- Node.js 18+ dan git.
- Coding agent yang mendukung folder skills (Claude Code `~/.claude/skills/`, Codex, Antigravity, dll.).
- **Container/VM sekali pakai** (Docker, devcontainer, atau sandbox) — repo yang diaudit bisa saja berisi *prompt injection* di komentar/README.
- Anggaran token: menurut postingan @iamcodesavan, repo kecil ±20–40 menit; repo menengah ±1–2,5 jam (≈ US$17–51 token). Anggap angka ini indikatif.

## Instalasi
```bash
git clone https://github.com/cloudflare/security-audit-skill
cp -rL security-audit-skill/skills/security-audit ~/.claude/skills/
```
Untuk harness lain, salin folder `skills/security-audit` ke direktori skill harness tersebut. Jangan menaruh token/API key di dalam folder skill.

## Langkah Kerja
1. **Siapkan sandbox**: clone repo target ke container tanpa kredensial produksi, matikan akses jaringan keluar bila tidak diperlukan.
2. **Buka agent di root proyek** lalu minta: `security audit this codebase` (atau batasi: `security audit the auth and payments modules`).
3. **Fase pemetaan**: agent membaca entry point, router, middleware auth, data store, dan batas kepercayaan (*trust boundaries*).
4. **Fase hunting**: hunting agent per kelas bug (authn/authz, injection, SSRF, deserialization, secrets, logika bisnis) menelusuri *source → sink*.
5. **Fase verifikasi**: agent kedua mencoba membantah tiap temuan; hanya yang lolos yang masuk laporan.
6. **Baca laporan**: setiap temuan berisi jalur serangan, dampak, saran perbaikan, dan status verifikasi.
7. **Lanjutkan ke triage** dengan [`anti-slop-security-triage`](../anti-slop-security-triage/SKILL.md): cek mitigasi eksisting, reproduksi bersih, CVSS konservatif.
8. **Perbaiki & tes regresi**: tulis unit/integration test untuk setiap temuan valid, lalu jalankan audit ulang pada diff (gabungkan dengan [`pr-appsec-verification-loop`](../pr-appsec-verification-loop/SKILL.md)).

## Tips
- Audit per modul untuk repo besar agar biaya token terkendali.
- Simpan laporan di luar repo publik sampai perbaikan dirilis.
- Kombinasikan dengan [`agent-skill-supply-chain-vetting`](../agent-skill-supply-chain-vetting/SKILL.md) sebelum memasang skill audit apa pun dari internet.
