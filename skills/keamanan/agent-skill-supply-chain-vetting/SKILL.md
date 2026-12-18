---
name: agent-skill-supply-chain-vetting
description: "Periksa skill/plugin/MCP agent dari internet sebelum dipercaya (NVIDIA SkillSpector), lalu pasang guardrail perintah destruktif (Safety Net) dan auto-approve bash yang aman (Dippy) untuk Claude Code/Codex."
---

# Agent Skill Supply-Chain Vetting & Guardrails

Skill dan MCP server sekarang dipasang semudah `npx skills add ...`. Itu juga berarti satu `SKILL.md` atau script bawaan yang jahat bisa membaca `~/.ssh`, mengirim token, atau menjalankan `rm -rf`. Skill ini merangkum pola defensif yang sedang ramai di X: **scan dulu, pasang guardrail, baru beri izin.**

> **Sumber tren X (Des 2026):**
> - [@falconhere1](https://x.com/falconhere1/status/2131341351379780008) — Dec 11, 2026 · stack keamanan Claude Code: `NVIDIA/SkillSpector`, Safety Net (`kenryu42/…`), `ldayton/Dippy`, `Claude-BugHunter` (khusus target sendiri)
> - [@noesisvoid7](https://x.com/noesisvoid7/status/2132943200662729069) — Dec 16, 2026 · guardrail perintah destruktif di `garrytan/gstack`
>
> **Repo yang disebut:**
> - https://github.com/NVIDIA/SkillSpector — scan skill agent sebelum dipercaya
> - https://github.com/ldayton/Dippy — auto-approve perintah bash yang aman saja
> - Safety Net oleh `kenryu42` — memblokir `rm -rf` / `git reset --hard` (tautan di postingan terpotong; cari repo resminya di profil GitHub kenryu42 dan verifikasi sebelum memasang)
> - https://github.com/garrytan/gstack — kumpulan skill engineering dengan guardrail destruktif

## Prasyarat
- Coding agent dengan dukungan skills/hooks (Claude Code, Codex, Antigravity, Cursor).
- Python/Node sesuai kebutuhan tiap tool (lihat README masing-masing repo).
- Git untuk *pin* versi skill ke commit tertentu.

## Langkah Kerja
1. **Inventaris**: daftar semua skill, plugin, hook, dan MCP server yang terpasang (global + per proyek). Catat sumber, versi/commit, dan izin yang diminta.
2. **Pin versi**: pasang skill dari commit hash tertentu, bukan `main` yang bisa berubah diam-diam.
3. **Scan statis sebelum pasang** (SkillSpector atau review manual):
   - Instruksi tersembunyi/prompt injection di `SKILL.md` (teks putih, HTML comment, unicode tak terlihat).
   - Script yang membaca `~/.ssh`, `~/.aws`, `.env`, keychain, atau browser profile.
   - Panggilan jaringan keluar (`curl`, `fetch`, webhook) yang tidak dijelaskan.
   - Perintah destruktif (`rm -rf`, `git push --force`, `DROP TABLE`) dan auto-update diri sendiri.
4. **Pasang guardrail runtime**:
   - Safety Net / hook *pre-tool-use* untuk memblokir perintah destruktif kecuali disetujui manusia.
   - Dippy (atau allowlist sejenis) agar hanya perintah read-only/aman yang auto-approve; sisanya tetap minta konfirmasi.
5. **Isolasi**: jalankan skill baru pertama kali di container/sandbox tanpa kredensial produksi.
6. **Audit berkala**: ulangi scan setiap update skill; hapus skill yang tidak dipakai.
7. **Laporkan**: jika menemukan skill berbahaya di marketplace/registry publik, laporkan ke pemelihara registry atau lewat SECURITY.md repo — jangan menyebarkan ulang payload-nya.

## Checklist Cepat Sebelum `npx skills add`
- [ ] Repo resmi (org/pemilik jelas), bukan fork typo-squat.
- [ ] Sudah dibaca `SKILL.md` + semua script di folder skill.
- [ ] Tidak ada secret/token yang diminta ditaruh di file skill.
- [ ] Versi di-pin ke commit.
- [ ] Guardrail destruktif aktif.

## Terkait
- [`cloudflare-security-audit-skill`](../cloudflare-security-audit-skill/SKILL.md)
- [`pr-appsec-verification-loop`](../pr-appsec-verification-loop/SKILL.md)
