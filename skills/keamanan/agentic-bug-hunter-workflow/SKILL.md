---
name: agentic-bug-hunter-workflow
description: "Metodologi bug bounty 5 fase ketat (Scope Lock, Recon, Targeted Hunt, Validation, CVSS/PoC Report) untuk riset keamanan yang sah/authorized."
---

# Agentic 5-Phase Authorized Bug Bounty Workflow

Kerangka kerja riset bug bounty 5 fase yang disiplin dan *scope-enforced* untuk AI agent & white-hat researcher—memastikan setiap pengujian tetap berada dalam batas izin (*rules of engagement*) dan menghasilkan laporan berkualitas tinggi.

> **Sumber tren X (Okt–Des 2026):**
> - [@HackingTeam77](https://x.com/HackingTeam77/status/2113148812013310425) — *OpenCode CLI + Agentic-Bug-Hunter 5-Phase Methodology* (`awarexone/Agentic-Bug-Hunter`)
> - [@Zerodaylabowner](https://x.com/Zerodaylabowner/status/2124033081463972179) — *Complete Scope-Enforced HackerOne Researcher Workspace*

## Aturan Wajib (Authorized & Ethical Only)
- **Hanya uji aset yang secara eksplisit tercantum dalam cakupan program bug bounty resmi** (HackerOne, Bugcrowd, Intigriti, Immunefi, atau VDP organisasi) atau lab lokal milik sendiri.
- **Patuhi batasan rate-limit, larangan DoS/social engineering, dan aturan penanganan data** (jangan eksfiltrasi PII nyata—gunakan akun uji milik sendiri).

## 5 Fase Eksekusi

### Fase 1 — Scope Lock (Kunci Batas Target)
- Simpan daftar `in_scope.txt` dan `out_of_scope.txt` sebelum menjalankan alat apa pun.
- Verifikasi wildcard domain, pengecualian subdomain, header identifikasi wajib (mis. `X-HackerOne-Research`), dan batas request/detik.
- Terapkan filter otomatis di semua perintah recon agar host *out-of-scope* langsung dibuang sebelum di-probe.

### Fase 2 — Recon Terstruktur (Pasif → Aktif In-Scope)
- **Pasif dulu**: certificate transparency, arsip URL, DNS publik, dokumentasi API/OpenAPI, dan JS bundle publik.
- **Aktif terbatas in-scope**: enumerasi subdomain + cek host aktif (`httpx`) + crawling ringan (`katana`) + deteksi teknologi & endpoint baru.
- Prioritaskan fitur baru, area autentikasi, manajemen peran (*RBAC*), pembayaran, integrasi webhook, dan API GraphQL/REST.

### Fase 3 — Targeted Vulnerability Analysis (Manual + Berbantuan Agen)
Fokus pada kelas celah bernilai tinggi yang sering luput dari scanner mentah:
- **Access Control**: IDOR / BOLA / BFLA antar akun uji milik sendiri (User A vs User B).
- **Auth & Session**: kelemahan OAuth `redirect_uri`/state, reset password, token lifecycle, privilege escalation.
- **Business Logic**: race condition pada kupon/saldo/state machine, bypass langkah checkout/approval.
- **Server-Side & API**: SSRF terkendali ke callback milik sendiri, mass assignment, GraphQL authorization gap, dan file upload validation.

### Fase 4 — Validasi & Pembuktian Minimal (Zero False-Positive)
- Reproduksi ulang dari sesi bersih (*clean browser/curl*) minimal 2 kali.
- Buktikan dampak keamanan nyata dengan *minimum-impact PoC* (tanpa merusak data atau mengganggu layanan produksi).
- Catat request/response HTTP ter-redaksi (hapus token/cookie sensitif sebelum disimpan).

### Fase 5 — Pelaporan Profesional (Triage-Ready)
Susun laporan yang langsung mudah diverifikasi oleh tim triage:
1. **Judul ringkas** (Kelas Celah + Komponen + Dampak)
2. **Aset & Severity** (perkiraan CVSS v3.1/v4.0 + CWE terkait)
3. **Ringkasan & Root Cause**
4. **Langkah Reproduksi** (urutan bernomor + contoh `curl`/request minimal)
5. **Dampak Keamanan** (jelas, faktual, tidak dilebih-lebihkan)
6. **Rekomendasi Perbaikan** (konkret di level kode/konfigurasi)
