# AGENTS.md — Serbaguna Skill (Cross-Agent Guide)

Repositori ini mengikuti standar terbuka **Agent Skills** (`SKILL.md` dengan YAML frontmatter `name` & `description`) sekaligus menyertakan metadata `skill.yaml` agar langsung siap pakai di **Antigravity, Claude Code, Codex CLI, Cursor, Gemini CLI, OpenCode, Windsurf**, dan agent lain yang membaca `.agents/skills/`.

## Struktur Direktori
- `skills/<kategori>/<nama-skill>/` — Setiap skill berdiri sendiri dengan `SKILL.md` (wajib ber-frontmatter YAML) + `skill.yaml` + aset/referensi/skrip opsional.
- `workflows/<kategori>/` — Alur kerja end-to-end terstruktur yang merangkai beberapa skill secara berurutan.
- `scripts/build-catalog.mjs` — Generator & validator katalog (`--check`, `--fix-frontmatter`).
- `scripts/install-skills.mjs` (plus wrapper `install.sh` / `install.ps1`) — Installer lintas semua agent.

## Aturan Lintas Agent & Portabilitas
1. **Path Portabel:** Bila `SKILL.md` menyebut `<SKILL_DIR>` atau `<SKILLS_ROOT>`, resolusikan ke folder tempat skill tersebut terpasang di mesin pengguna (misalnya `~/.claude/skills/<skill>`, `~/.codex/skills/<skill>`, `~/.agents/skills/<skill>`, atau `~/.gemini/config/plugins/<plugin>/skills/<skill>`).
2. **Higienitas Workspace:** Jangan membuat folder proyek/output render di dalam folder skill atau repo ini; buat proyek baru di folder kerja terpisah.
3. **Kredensial & API Berbayar:** Jangan pernah menaruh API key atau token di file skill. Selalu gunakan environment variable dan konfirmasi estimasi biaya sebelum memanggil API berbayar.
4. **Kontribusi Skill Baru:**
   - Masukkan ke `skills/<kategori>/<nama-skill>/` dengan `SKILL.md` ber-frontmatter YAML (`name`, `description`) dan `skill.yaml`.
   - Jalankan `node scripts/build-catalog.mjs` lalu `node scripts/build-catalog.mjs --check` sebelum commit.
