# Workflow 01: Authorized Bug Bounty 5-Phase Pipeline

> **Kategori:** Keamanan (Bug Bounty & White Hat)  
> **Aturan Mutlak:** Hanya untuk program bug bounty resmi / aset dengan izin tertulis (*Rules of Engagement*) atau lab lokal milik sendiri.

## Skill yang Dirangkai
1. [`agentic-bug-hunter-workflow`](../../skills/keamanan/agentic-bug-hunter-workflow/SKILL.md)
2. [`amass`](../../skills/keamanan/amass/SKILL.md) & [`webcheck`](../../skills/keamanan/webcheck/SKILL.md)
3. [`bug-bounty-latest`](../../skills/keamanan/bug-bounty-latest/SKILL.md)
4. [`sandboxed-multi-agent-security-assessment`](../../skills/keamanan/sandboxed-multi-agent-security-assessment/SKILL.md)
5. [`anti-slop-security-triage`](../../skills/keamanan/anti-slop-security-triage/SKILL.md)

## Diagram Alur

```mermaid
flowchart LR
    A[Program Policy] --> B[1. Scope Lock & Rate Limit]
    B --> C[2. Passive → Active In-Scope Recon]
    C --> D[3. Targeted Hunt per Domain]
    D --> E[4. Anti-Slop Validation Gate]
    E -->|Lolos Bukti| F[5. Triage-Ready Report & Responsible Disclosure]
    E -->|False Positive| D
```

## Langkah Eksekusi Berurutan

1. **Fase 1 — Scope Lock**
   - Ekstrak daftar domain/IP `in_scope` dan `out_of_scope`, batas rate-limit, serta header identifikasi researcher.
   - Siapkan dua akun uji milik sendiri (User A & User B) untuk pengujian *access control* yang aman.
2. **Fase 2 — Recon Pasif ke Aktif Terbatas**
   - Jalankan recon pasif (`amass` passive, `webcheck`, arsip JS/OpenAPI) terlebih dahulu.
   - Lanjutkan active probing hanya pada host `in_scope` (`httpx`, `katana`) dan simpan state di knowledge store agar tidak mengulang scan.
3. **Fase 3 — Targeted Hunt (Fokus Dampak Tinggi)**
   - Prioritaskan endpoint kritis: autentikasi/OAuth, pembayaran, RBAC/multi-tenant, GraphQL, file upload, dan fitur yang baru dirilis.
   - Uji kategori dari checklist domain (`bug-bounty-latest` / `sandboxed-multi-agent-security-assessment`) tanpa traffic destruktif.
4. **Fase 4 — Anti-Slop Validation Gate**
   - Terapkan semua 5 gate di `anti-slop-security-triage`: tolak temuan teoretis, cek mitigasi arsitektur, reproduksi ulang minimal 2x di sesi bersih.
   - Redaksi seluruh cookie, token, atau data sensitif dari log bukti.
5. **Fase 5 — Responsible Disclosure Report**
   - Tulis laporan lengkap: Judul, Aset, CVSS/CWE realistis, Root Cause, Langkah Reproduksi minimal, Dampak nyata, dan Saran Remediasi.
