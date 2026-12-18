---
name: pr-appsec-verification-loop
description: "Alur audit keamanan otomatis di setiap Pull Request (SAST, secret scan, dependency/IaC, API fuzzing, dan laporan untested surface sebelum merge)."
---

# White-Hat PR AppSec & Sandbox Verification Loop

Alur kerja keamanan defensif (*white-hat AppSec*) untuk coding agent dan tim engineering yang memverifikasi setiap perubahan kode/PR secara terukur, menghasilkan bukti mesin (*machine-readable evidence*), dan secara transparan mencatat area yang belum teruji (*untested surface*).

> **Sumber tren X (Nov 2026):**
> - [@imranye](https://x.com/imranye/status/2120285468579487900) — *`offense.sh`: Coding-Agent Security & AppSec Loop on Every PR* (menyatukan `opengrep`, `gitleaks`, `trivy`, `schemathesis`, `ZAP`, dan `nuclei`)

## Kapan Menggunakan Skill Ini
- Saat meninjau Pull Request, menyiapkan rilis aplikasi web/API, atau mengintegrasikan pengecekan keamanan otomatis ke workflow coding agent.
- Saat ingin memverifikasi perbaikan celah keamanan (*remediation retest*) di sandbox lokal/CI sebelum deploy ke produksi.

## Matriks Lapisan Pengecekan

| Lapisan | Tool Standar | Fokus Pemeriksaan |
|---|---|---|
| 1. SAST / Pola Kode | `opengrep` / `semgrep` | Injection, unsafe deserialization, auth bypass, misconfig framework |
| 2. Secret Scanning | `gitleaks` | API key, private key, token GitHub/Cloud yang tidak sengaja ter-commit |
| 3. Dependency, Container & IaC | `trivy` | CVE kritis pada package, Dockerfile, Terraform/Kubernetes manifest |
| 4. CI/CD Hardening | Review `.github/workflows/` | `pull_request_target`, injeksi ekspresi `${{ }}`, izin `GITHUB_TOKEN` berlebih |
| 5. API Schema Fuzzing | `schemathesis` | Fuzzing otomatis berbasis spesifikasi OpenAPI/GraphQL pada instance staging/lokal |
| 6. DAST Terisolasi | `OWASP ZAP`, `nuclei` | Scan terarah terhadap instance sandbox/staging untuk regresi keamanan |

## Siklus Verifikasi (Test → Fix → Retest)

1. **Diff & Surface Mapping**
   - Identifikasi file yang berubah, endpoint baru/diubah, izin baru, dan dependensi baru.
2. **Static & Supply-Chain Gate**
   - Jalankan SAST (`opengrep`), secret scan (`gitleaks`), dan dependency/IaC scan (`trivy`). Blokir merge bila ada secret aktif atau CVE *Critical/High* yang dapat dieksploitasi.
3. **Sandbox Dynamic Check (Jika App Bisa Dijalankan Lokal/Staging)**
   - Jalankan aplikasi di lingkungan terisolasi/disposable, lalu uji endpoint terdampak dengan `schemathesis` / tes integrasi otorisasi.
4. **Evidence & Explicit Untested-Surface Report**
   - Laporkan hasil dalam format terstruktur:
     - **Verified Findings** (bukti + lokasi kode + cara reproduksi)
     - **Remediated & Retested** (hasil verifikasi ulang setelah patch)
     - **Untested Surface** (bagian yang tidak bisa diuji karena butuh kredensial eksternal, payment gateway, atau layanan pihak ketiga — wajib dicatat eksplisit, jangan diasumsikan aman).
