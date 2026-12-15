# Workflow 02: White-Hat PR AppSec & Sandbox Verification Loop

> **Kategori:** Keamanan (White Hat / Defensive AppSec)  
> **Cocok untuk:** Audit keamanan otomatis pada Pull Request, pre-release security gate, dan verifikasi perbaikan celah (*remediation retest*).

## Skill yang Dirangkai
1. [`pr-appsec-verification-loop`](../../skills/keamanan/pr-appsec-verification-loop/SKILL.md)
2. [`anti-slop-security-triage`](../../skills/keamanan/anti-slop-security-triage/SKILL.md)

## Diagram Alur

```mermaid
flowchart LR
    A[PR / Branch Perubahan] --> B[1. Diff & Attack Surface Mapping]
    B --> C[2. Static Gate: SAST + Secrets + Trivy]
    C --> D[3. Sandbox Dynamic Check: API Fuzzing / DAST]
    D --> E[4. Anti-Slop Triage & Patch]
    E --> F[5. Retest & Laporan Evidence + Untested Surface]
```

## Langkah Eksekusi Berurutan

1. **Diff & Surface Mapping**
   - Periksa perubahan route/endpoint, skema auth/RBAC, file CI/CD (`.github/workflows/`), dan dependensi baru pada PR.
2. **Static & Supply-Chain Gate**
   - Jalankan `opengrep`/`semgrep` (SAST), `gitleaks` (secret scanning), dan `trivy` (dependency, container, IaC).
3. **Dynamic Verification di Sandbox Terisolasi**
   - Jika aplikasi dapat dijalankan di sandbox lokal/staging, jalankan `schemathesis` (fuzzing OpenAPI/GraphQL) dan pengecekan otorisasi antar peran.
4. **Anti-Slop Triage & Perbaikan**
   - Saring false positive lewat `anti-slop-security-triage` (verifikasi `file:line` *source-to-sink*).
   - Perbaiki celah yang tervalidasi langsung di branch PR.
5. **Retest & Transparansi Coverage**
   - Jalankan ulang pengujian untuk memastikan celah benar-benar tertutup.
   - Sertakan ringkasan **Verified Findings**, **Remediated & Retested**, serta daftar eksplisit **Untested Surface** pada deskripsi PR.
