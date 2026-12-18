---
name: sandboxed-multi-agent-security-assessment
description: "Arsitektur asesmen keamanan multi-agent terisolasi (Planner + Worker sandbox, shared knowledge graph, dan checklist domain terstruktur untuk pengujian authorized)."
---

# Sandboxed Multi-Agent Security Assessment & Domain Checklists

Pola arsitektur asesmen keamanan terstruktur menggunakan pembagian peran *Planner + Isolated Worker Agents*, basis pengetahuan bersama untuk mencegah pemindaian duplikat, serta checklist lintas domain untuk pengujian yang sah (*authorized pentest / bug bounty / CTF*).

> **Sumber tren X (Mei–Des 2026):**
> - [@dyp2006dp](https://x.com/dyp2006dp/status/2131623999130186053) — *`R3DRUN3/loop`: Sandboxed Multi-Agent Security Assessment Framework* (`github.com/R3DRUN3/loop`)
> - [@ceogalxe](https://x.com/ceogalxe/status/2051437712276848721) — *`yaklang/hack-skills`: 101 Structured `SKILL.md` Files Across 14 Domains* (`github.com/yaklang/hack-skills`)

## Kapan Menggunakan Skill Ini
- Mengelola asesmen keamanan pada target berlingkup luas (banyak subdomain, API, mobile/web, atau smart contract) secara sistematis tanpa tumpang tindih antar agen.
- Membangun lab riset keamanan/pentest internal yang terisolasi (*least privilege* & *sandboxed*).

## Arsitektur 4 Komponen Inti

1. **Planner Agent (Orkestrator & Penjaga Scope)**
   - Memecah target *in-scope* menjadi unit kerja kecil per layanan/domain.
   - Menentukan urutan uji berdasarkan prioritas risiko dan mencegah *rate-limit overload*.
2. **Isolated Worker Agents (Sandbox)**
   - Menjalankan tool recon/audit di kontainer/VM terisolasi (mis. `gVisor` / Docker tanpa akses host sensitif) dengan izin minimal (*read-only* terhadap konfigurasi scope).
   - Tool MCP standar: `Subfinder`, `httpx`, `Katana`, `Nuclei` (hanya template aman & in-scope).
3. **Shared Knowledge Graph (SQLite / State Store)**
   - Mencatat host, port, endpoint, parameter, dan status pengujian yang sudah selesai agar worker tidak mengulang scan yang sama.
4. **Verifier & Reporter Agent**
   - Memvalidasi bukti mentah dari worker memakai aturan anti-slop, memetakan CWE/CVSS, dan menghasilkan ringkasan remediasi terstruktur.

## Peta Domain Checklist Terstruktur (14 Area Referensi)
Gunakan pendekatan hierarkis (pilih hanya domain yang relevan dengan target *in-scope*):
1. **Web Core**: Input handling, XSS, SSRF, SSTI, XXE, request smuggling, CORS/CSRF.
2. **API Security**: REST & GraphQL schema, BOLA/IDOR, BFLA, rate limit, batching abuse.
3. **Auth & Session**: OAuth/OIDC, JWT validation, MFA/recovery flow, session fixation.
4. **Business Logic**: Workflow bypass, race conditions, pricing/quota integrity.
5. **Cloud & Infrastructure**: Storage permissions, metadata protection, CI/CD & secret hygiene.
6. **Smart Contracts / Web3** (jika in-scope): Reentrancy, oracle/TWAP, signature replay, upgradeable proxy storage.
7. **AI / LLM Backends** (jika in-scope): Prompt injection ke tool-use berbahaya, kebocoran data lintas tenant, SSRF/SSTI di backend agent.

## Prinsip Keamanan Operasional
- Isolasi kredensial uji dan data target per engagement/program (jangan mencampur artefak antar klien/program).
- Selalu aktifkan *audit log* atas setiap perintah yang dijalankan agen untuk transparansi dan kepatuhan *rules of engagement*.
