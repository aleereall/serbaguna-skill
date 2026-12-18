#!/usr/bin/env node
/**
 * Serbaguna Skill — Catalog Generator & Validator
 *
 * Usage:
 *   node scripts/build-catalog.mjs                   # Regenerate README.md, CATALOG.md, and skills/<cat>/README.md
 *   node scripts/build-catalog.mjs --fix-frontmatter # Add missing YAML frontmatter to SKILL.md (from skill.yaml) + regenerate
 *   node scripts/build-catalog.mjs --check           # Validate skills, frontmatter & verify generated docs are up to date (CI)
 */

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");
const SKILLS_DIR = path.join(ROOT, "skills");
const CHECK_MODE = process.argv.includes("--check");
const FIX_FRONTMATTER = process.argv.includes("--fix-frontmatter");

const CATEGORIES = [
  {
    slug: "video-animasi",
    label: "Video & Animasi",
    summary: "Blender, 3D/WebGL, Roblox animation, motion design, Remotion, FFmpeg, AI video",
  },
  {
    slug: "pengembangan-software",
    label: "Pengembangan Software",
    summary: "Coding workflow, arsitektur, testing, tooling, dan automasi",
  },
  {
    slug: "produktivitas",
    label: "Produktivitas",
    summary: "Riset, catatan, dokumentasi, dan alur kerja harian",
  },
  {
    slug: "desain-grafis",
    label: "Desain Grafis",
    summary: "UI/UX, aset visual, ilustrasi, dan sistem desain",
  },
  {
    slug: "bisnis-pemasaran",
    label: "Bisnis & Pemasaran",
    summary: "Strategi produk, riset pasar, dan growth",
  },
  {
    slug: "musik-audio",
    label: "Musik & Audio",
    summary: "Produksi audio, musik, dan pemrosesan suara",
  },
  {
    slug: "game-dev",
    label: "Game Dev",
    summary: "Pengembangan game, pipeline aset, dan tooling",
  },
  {
    slug: "keamanan",
    label: "Keamanan",
    summary: "Audit keamanan, hardening, dan praktik aman",
  },
  {
    slug: "penulisan-konten",
    label: "Penulisan & Konten",
    summary: "Copywriting, skrip, dan alur konten",
  },
  {
    slug: "lainnya",
    label: "Lainnya",
    summary: "Utilitas dan eksperimen lintas kategori",
  },
];

function unquoteYaml(val) {
  const s = val.trim();
  if (s.startsWith('"') && s.endsWith('"') && s.length >= 2) {
    return s
      .slice(1, -1)
      .replace(/\\"/g, '"')
      .replace(/\\n/g, " ")
      .replace(/\\\\/g, "\\");
  }
  if (s.startsWith("'") && s.endsWith("'") && s.length >= 2) {
    return s.slice(1, -1).replace(/''/g, "'");
  }
  return s;
}

function parseSimpleYaml(text) {
  const result = {};
  const lines = text.replace(/\r\n/g, "\n").split("\n");
  let i = 0;
  while (i < lines.length) {
    const line = lines[i];
    if (!line.trim() || line.trim().startsWith("#")) {
      i++;
      continue;
    }
    const match = line.match(/^([A-Za-z0-9_-]+):\s*(.*)$/);
    if (!match) {
      i++;
      continue;
    }
    const key = match[1];
    const rest = match[2].trim();
    if (rest === ">" || rest === ">-" || rest === "|" || rest === "|-") {
      const chunks = [];
      i++;
      while (i < lines.length && (/^\s+/.test(lines[i]) || lines[i].trim() === "")) {
        if (lines[i].trim() !== "") chunks.push(lines[i].trim());
        i++;
      }
      result[key] = chunks.join(" ").trim();
    } else if (rest === "") {
      // Possible list or indented block
      const chunks = [];
      i++;
      while (i < lines.length && /^\s+/.test(lines[i])) {
        chunks.push(lines[i].trim());
        i++;
      }
      result[key] = chunks.join(" ").trim();
    } else {
      result[key] = unquoteYaml(rest);
      i++;
    }
  }
  return result;
}

function extractSkillMdFallback(mdText) {
  const clean = mdText.replace(/\r\n/g, "\n");
  const fmMatch = clean.match(/^---\n([\s\S]*?)\n---/);
  if (fmMatch) {
    const fm = parseSimpleYaml(fmMatch[1]);
    if (fm.description) return fm.description;
  }
  const lines = clean.split("\n");
  for (const line of lines) {
    const t = line.trim();
    if (!t || t.startsWith("#") || t.startsWith(">") || t.startsWith("---") || t.startsWith("|")) {
      continue;
    }
    return t;
  }
  return "";
}

function cleanCell(str, maxLen = 180) {
  let s = (str || "")
    .replace(/\r?\n/g, " ")
    .replace(/\s+/g, " ")
    .replace(/\|/g, "\\|")
    .trim();
  if (s.length > maxLen) {
    s = s.slice(0, maxLen - 1).trimEnd() + "…";
  }
  return s;
}

function scanJunkAndSecrets(dir, errors) {
  const JUNK = new Set([".DS_Store", "Thumbs.db", "desktop.ini"]);
  const MAX_BYTES = 50 * 1024 * 1024; // 50 MB safety cap (GitHub hard limit is 100 MB)
  const SECRET_PATTERNS = [
    /\bghp_[A-Za-z0-9]{20,}\b/,
    /\bgho_[A-Za-z0-9]{20,}\b/,
    /\bgithub_pat_[A-Za-z0-9_]{20,}\b/,
    /\bAIza[0-9A-Za-z_-]{35}\b/,
  ];
  const PERSONAL_PATH_PATTERN = /C:\\Users\\Lenovo\b|\/Users\/Lenovo\b/i;

  function walk(current) {
    for (const entry of fs.readdirSync(current, { withFileTypes: true })) {
      const full = path.join(current, entry.name);
      if (entry.isDirectory()) {
        if (entry.name === "__pycache__" || entry.name === "node_modules") {
          errors.push(`Folder sampah ditemukan: ${path.relative(ROOT, full)}`);
          continue;
        }
        walk(full);
      } else {
        if (JUNK.has(entry.name) || entry.name.endsWith(".pyc")) {
          errors.push(`File sampah ditemukan: ${path.relative(ROOT, full)}`);
          continue;
        }
        const stat = fs.statSync(full);
        if (stat.size > MAX_BYTES) {
          errors.push(`File terlalu besar (>50 MB): ${path.relative(ROOT, full)} (${(stat.size / 1024 / 1024).toFixed(1)} MB)`);
        }
        if (/\.(md|yaml|yml|json|py|js|mjs|ts|sh|luau)$/i.test(entry.name)) {
          const content = fs.readFileSync(full, "utf8");
          for (const pat of SECRET_PATTERNS) {
            const m = content.match(pat);
            if (m) {
              const body = m[0].replace(/^(ghp_|gho_|github_pat_|AIza)/, "");
              if (/^([xX0*])\1+$/.test(body)) continue;
              errors.push(`Kemungkinan secret/token ditemukan di: ${path.relative(ROOT, full)}`);
            }
          }
          if (entry.name === "SKILL.md" && PERSONAL_PATH_PATTERN.test(content)) {
            errors.push(`Path lokal mesin pribadi ditemukan di: ${path.relative(ROOT, full)}`);
          }
        }
      }
    }
  }
  walk(dir);
}

function parseFrontmatter(mdText) {
  const clean = mdText.replace(/^\uFEFF/, "").replace(/\r\n/g, "\n");
  const match = clean.match(/^---\n([\s\S]*?)\n---/);
  if (!match) return null;
  return parseSimpleYaml(match[1]);
}

function main() {
  const errors = [];
  const warnings = [];

  if (!fs.existsSync(SKILLS_DIR)) {
    console.error("Error: folder skills/ tidak ditemukan.");
    process.exit(1);
  }

  const diskCats = fs
    .readdirSync(SKILLS_DIR, { withFileTypes: true })
    .filter((d) => d.isDirectory() && !d.name.startsWith("."))
    .map((d) => d.name)
    .sort();

  const knownSlugs = new Set(CATEGORIES.map((c) => c.slug));
  for (const dc of diskCats) {
    if (!knownSlugs.has(dc)) {
      errors.push(`Kategori baru "${dc}" belum terdaftar di scripts/build-catalog.mjs`);
    }
  }

  const catalog = [];
  let totalSkills = 0;

  for (const cat of CATEGORIES) {
    const catDir = path.join(SKILLS_DIR, cat.slug);
    if (!fs.existsSync(catDir)) {
      errors.push(`Folder kategori tidak ditemukan: skills/${cat.slug}`);
      continue;
    }

    const skillDirs = fs
      .readdirSync(catDir, { withFileTypes: true })
      .filter((d) => d.isDirectory() && !d.name.startsWith("."))
      .map((d) => d.name)
      .sort((a, b) => a.localeCompare(b));

    const skills = [];
    for (const slug of skillDirs) {
      const sdir = path.join(catDir, slug);
      const yamlPath = path.join(sdir, "skill.yaml");
      const mdPath = path.join(sdir, "SKILL.md");

      if (!fs.existsSync(mdPath)) {
        errors.push(`Missing SKILL.md: skills/${cat.slug}/${slug}`);
        continue;
      }
      if (!fs.existsSync(yamlPath)) {
        errors.push(`Missing skill.yaml: skills/${cat.slug}/${slug}`);
        continue;
      }

      const yamlData = parseSimpleYaml(fs.readFileSync(yamlPath, "utf8"));
      let mdText = fs.readFileSync(mdPath, "utf8");

      const name = yamlData.name || slug;
      const title = yamlData.title || name;
      let description = yamlData.description || extractSkillMdFallback(mdText);

      let fm = parseFrontmatter(mdText);
      if (!fm || !fm.name || !fm.description) {
        if (FIX_FRONTMATTER && !CHECK_MODE) {
          const cleanBody = mdText.replace(/^\uFEFF/, "").replace(/\r\n/g, "\n");
          const safeDesc = JSON.stringify((description || title).replace(/\r?\n/g, " ").replace(/\s+/g, " ").trim());
          if (!fm) {
            mdText = `---\nname: ${slug}\ndescription: ${safeDesc}\n---\n\n${cleanBody}`;
          } else {
            const fmEnd = cleanBody.indexOf("\n---", 3);
            const rest = cleanBody.slice(fmEnd + 4).replace(/^\n+/, "");
            const fmName = fm.name || slug;
            const fmDesc = JSON.stringify((fm.description || description || title).replace(/\r?\n/g, " ").replace(/\s+/g, " ").trim());
            mdText = `---\nname: ${fmName}\ndescription: ${fmDesc}\n---\n\n${rest}`;
          }
          fs.writeFileSync(mdPath, mdText, "utf8");
          fm = parseFrontmatter(mdText);
        } else {
          errors.push(`SKILL.md tidak memiliki YAML frontmatter valid (name + description): skills/${cat.slug}/${slug}/SKILL.md (jalankan: node scripts/build-catalog.mjs --fix-frontmatter)`);
        }
      }

      if (!yamlData.name) {
        warnings.push(`skills/${cat.slug}/${slug}/skill.yaml tidak memiliki field "name"`);
      }
      if (!description) {
        errors.push(`Deskripsi kosong: skills/${cat.slug}/${slug}`);
      }

      skills.push({
        slug,
        name,
        title: cleanCell(title, 90),
        description: cleanCell(description, 175),
      });
    }

    totalSkills += skills.length;
    catalog.push({ ...cat, skills });
  }

  scanJunkAndSecrets(SKILLS_DIR, errors);

  // Build desired files
  const updates = [];

  // 1. Per-category READMEs
  for (const cat of catalog) {
    const lines = [
      `# ${cat.label}`,
      "",
      `> ${cat.summary}`,
      "",
      `Total skill di kategori ini: **${cat.skills.length}**.`,
      "",
      "| Skill | Deskripsi |",
      "|---|---|",
      ...cat.skills.map((s) => `| [\`${s.slug}\`](${s.slug}/) | ${s.description} |`),
      "",
      "[← Kembali ke halaman utama](../../README.md) · [Lihat Katalog Lengkap](../../CATALOG.md)",
      "",
    ];
    updates.push({
      file: path.join(SKILLS_DIR, cat.slug, "README.md"),
      content: lines.join("\n"),
    });
  }

  // 2. Master CATALOG.md
  const catLines = [
    "# Katalog Lengkap — Serbaguna Skill",
    "",
    `Total **${totalSkills} skill** dalam **${catalog.length} kategori** (dihasilkan otomatis oleh \`scripts/build-catalog.mjs\`).`,
    "",
    "## Daftar Isi",
    "",
    ...catalog.map(
      (c) => `- [${c.label}](#${c.slug}) (${c.skills.length} skill) — ${c.summary}`
    ),
    "",
    "---",
    "",
  ];

  for (const cat of catalog) {
    catLines.push(`<a id="${cat.slug}"></a>`);
    catLines.push(`## ${cat.label} (${cat.skills.length})`);
    catLines.push("");
    catLines.push(`> ${cat.summary}`);
    catLines.push("");
    catLines.push("| Skill | Deskripsi |");
    catLines.push("|---|---|");
    for (const s of cat.skills) {
      catLines.push(`| [\`${s.slug}\`](skills/${cat.slug}/${s.slug}/) | ${s.description} |`);
    }
    catLines.push("");
  }
  catLines.push("[← Kembali ke halaman utama](README.md)");
  catLines.push("");

  updates.push({
    file: path.join(ROOT, "CATALOG.md"),
    content: catLines.join("\n"),
  });

  // 3. Update root README.md markers
  const readmePath = path.join(ROOT, "README.md");
  if (fs.existsSync(readmePath)) {
    let readme = fs.readFileSync(readmePath, "utf8").replace(/\r\n/g, "\n");
    const tableBlock = [
      "<!-- CATALOG:START -->",
      "| Kategori | Jumlah | Cakupan |",
      "|---|---:|---|",
      ...catalog.map(
        (c) => `| [${c.label}](skills/${c.slug}/) | ${c.skills.length} | ${c.summary} |`
      ),
      `| **Total** | **${totalSkills}** | [Lihat katalog lengkap semua skill →](CATALOG.md) |`,
      "<!-- CATALOG:END -->",
    ].join("\n");

    const badgeBlock = [
      "<!-- BADGES:START -->",
      `![Total Skills](https://img.shields.io/badge/skills-${totalSkills}-blue?style=flat-square)`,
      `![Kategori](https://img.shields.io/badge/kategori-${catalog.length}-informational?style=flat-square)`,
      "![License: MIT](https://img.shields.io/badge/license-MIT-green?style=flat-square)",
      "<!-- BADGES:END -->",
    ].join("\n");

    if (readme.includes("<!-- CATALOG:START -->") && readme.includes("<!-- CATALOG:END -->")) {
      readme = readme.replace(
        /<!-- CATALOG:START -->[\s\S]*?<!-- CATALOG:END -->/,
        tableBlock
      );
    } else {
      errors.push("README.md tidak memiliki marker <!-- CATALOG:START --> / <!-- CATALOG:END -->");
    }

    if (readme.includes("<!-- BADGES:START -->") && readme.includes("<!-- BADGES:END -->")) {
      readme = readme.replace(
        /<!-- BADGES:START -->[\s\S]*?<!-- BADGES:END -->/,
        badgeBlock
      );
    }

    updates.push({ file: readmePath, content: readme });
  }

  // Apply or verify
  const stale = [];
  for (const u of updates) {
    const existing = fs.existsSync(u.file)
      ? fs.readFileSync(u.file, "utf8").replace(/\r\n/g, "\n")
      : null;
    if (existing !== u.content) {
      if (CHECK_MODE) {
        stale.push(path.relative(ROOT, u.file));
      } else {
        fs.writeFileSync(u.file, u.content, "utf8");
      }
    }
  }

  if (warnings.length > 0) {
    console.warn("Warnings:");
    for (const w of warnings) console.warn("  -", w);
  }

  if (CHECK_MODE && stale.length > 0) {
    errors.push(
      `File katalog belum sinkron (${stale.length} file): ${stale.join(", ")}. Jalankan: node scripts/build-catalog.mjs`
    );
  }

  if (errors.length > 0) {
    console.error("Validasi GAGAL:");
    for (const e of errors) console.error("  ✗", e);
    process.exit(1);
  }

  console.log(
    CHECK_MODE
      ? `✓ Validasi sukses: ${totalSkills} skill di ${catalog.length} kategori, semua katalog sinkron.`
      : `✓ Katalog diperbarui: ${totalSkills} skill di ${catalog.length} kategori.`
  );
}

main();
