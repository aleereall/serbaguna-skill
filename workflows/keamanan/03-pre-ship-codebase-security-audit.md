# Workflow 03: Pre-Ship Codebase Security Audit (Vetted Skills + Sandbox + Verify)

> **Kategori:** Keamanan (White Hat / AppSec)  
> **Aturan Mutlak:** Hanya untuk kode milik sendiri, repo klien dengan izin tertulis, atau program yang mengizinkan source review. Temuan pihak ketiga → coordinated disclosure.

## Skill yang Dirangkai
1. [`agent-skill-supply-chain-vetting`](../../skills/keamanan/agent-skill-supply-chain-vetting/SKILL.md) — scan skill audit sebelum dipasang + guardrail
2. [`cloudflare-security-audit-skill`](../../skills/keamanan/cloudflare-security-audit-skill/SKILL.md) — audit multi-fase + verifikasi agent kedua
3. [`authorized-ai-pentest-roe`](../../skills/keamanan/authorized-ai-pentest-roe/SKILL.md) — validasi dinamis di staging dengan RoE (opsional)
4. [`anti-slop-security-triage`](../../skills/keamanan/anti-slop-security-triage/SKILL.md) — 5 gerbang anti-slop
5. [`pr-appsec-verification-loop`](../../skills/keamanan/pr-appsec-verification-loop/SKILL.md) — regresi di setiap PR

## Diagram Alur

```mermaid
flowchart LR
    A[Otorisasi dan scope] --> B[1. Vet skill dan pasang guardrail]
    B --> C[2. Sandbox container tanpa secret produksi]
    C --> D[3. Audit multi-fase: map, hunt, verify]
    D --> E[4. Validasi dinamis di staging dengan RoE]
    E --> F[5. Anti-slop triage]
    F -->|Valid| G[6. Fix + regression test + PR AppSec loop]
    F -->|False positive| H[Catat sebagai known-safe]
    G --> I[7. Laporan dan disclosure bila pihak ketiga]
```

## Langkah Eksekusi Berurutan
1. **Otorisasi** — catat kepemilikan/izin, modul in-scope, dan batas biaya token (repo menengah bisa 1–2,5 jam, ±US$17–51 menurut laporan di X).
2. **Vet skill** — sebelum `cp -rL` skill audit, baca `SKILL.md` + script, pin ke commit, scan dengan SkillSpector; aktifkan Safety Net/Dippy agar perintah destruktif butuh persetujuan.
3. **Sandbox** — clone repo ke container sekali pakai tanpa kredensial produksi; batasi jaringan keluar. Repo target bisa mengandung prompt injection.
4. **Audit** — `security audit this codebase` (atau per modul). Simpan laporan di luar repo publik.
5. **Validasi dinamis (opsional)** — untuk temuan web/API, uji di **staging** dengan Strix/alat sejenis di bawah RoE tertulis dan approval operator.
6. **Triage** — semua temuan melewati 5 gerbang `anti-slop-security-triage`; turunkan yang hanya hardening.
7. **Perbaiki** — tiap temuan valid → patch + test regresi → PR yang lewat `pr-appsec-verification-loop`.
8. **Laporan** — ringkasan: temuan valid (CVSS konservatif), false positive, untested surface, biaya/waktu audit. Pihak ketiga → SECURITY.md / program resmi.

## Definition of Done
- [ ] Skill audit ter-pin & lolos vetting; guardrail aktif.
- [ ] Tidak ada secret di sandbox/log/laporan.
- [ ] Setiap temuan valid punya test regresi dan PR ter-merge.
- [ ] Laporan untested surface tersimpan untuk audit berikutnya.
