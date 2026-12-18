---
name: anti-slop-security-triage
description: "Skill verifikasi berlapis untuk menyaring false positive scanner AI, memvalidasi root cause di kode, dan memastikan hanya temuan terverifikasi yang dilaporkan."
---

# Anti-Slop Security Audit & False-Positive Triage

Skill disiplin verifikasi untuk mencegah **AI security slop** (laporan bug bounty/audit yang berasal dari tebakan LLM atau output scanner mentah tanpa bukti reproduksi nyata).

> **Sumber tren X (Des 2026):**
> - [@SkyzeeReal](https://x.com/SkyzeeReal/status/2131631665734959297) — *5 Anti-Slop AI Agent Skills for Bug Bounty & Security Audit* (menggabungkan `Claude-BugHunter`, `Agentic-Bug-Hunter`, `cloudflare/security-audit-skill`, `netresearch/security-audit-skill`, `cdmx-in/security-audit`)

## Kapan Menggunakan Skill Ini
- Sebelum mengirimkan laporan bug bounty agar tidak terkena penolakan *Informative / N/A* yang menurunkan reputasi akun.
- Saat mengaudit kode sumber (*white-box audit*) bersama AI agent agar temuan diverifikasi sampai jalur eksekusi (*source-to-sink*) dan kontrol mitigasi eksisting.

## 5 Gerbang Anti-Slop (Wajib Lolos Semua)

### Gate 1 — Bukti Kode atau Respons Nyata (No Speculation)
- Tolak setiap klaim "kemungkinan rentan" (*theoretical / best-practice only*).
- Untuk audit kode: tunjukkan exact `file:line` dari input (*source*), transformasi/sanitasi, hingga titik eksekusi (*sink*).
- Untuk pengujian black-box/gray-box: tunjukkan perbedaan respons HTTP yang deterministik sebelum dan sesudah pengujian.

### Gate 2 — Cek Kontrol Mitigasi & Konteks Arsitektur
Sebelum menaikkan temuan, periksa apakah sudah terblokir oleh:
- Middleware autentikasi/otorisasi atau *row-level security* di layer atas/bawah.
- Framework auto-escaping, parameterized query, CSP ketat, SameSite cookie, atau WAF/rate limiter yang benar-benar mencegah eksploitasi.
- Batasan *threat model* (mis. hanya bisa dilakukan oleh admin yang memang punya hak tersebut).

### Gate 3 — Verifikasi Reproduksibilitas Bersih
- Jalankan ulang langkah reproduksi dari nol pada lingkungan bersih / dua akun uji terpisah.
- Pastikan temuan tidak bergantung pada state lokal sisa pengujian sebelumnya.

### Gate 4 — Evaluasi Dampak Nyata & Severitas Jujur
- Pisahkan antara **Security Vulnerability** (bisa melanggar batas kepercayaan / CIA triad) vs **Hardening Suggestion** (header minor, versi server terbuka, self-XSS tanpa chain).
- Hitung CVSS secara konservatif sesuai kondisi riil (*Attack Complexity*, *Privileges Required*, *User Interaction*).

### Gate 5 — Checklist Sebelum Submit / Merge Audit
- [ ] Aset 100% berada dalam cakupan (*in-scope*).
- [ ] Tidak duplikat dengan *known issues* / pengecualian program.
- [ ] Bukti reproduksi minimal sudah diuji ulang dan bersih dari rahasia/PII pihak lain.
- [ ] Tersedia saran perbaikan yang spesifik dan dapat langsung diimplementasikan developer.
