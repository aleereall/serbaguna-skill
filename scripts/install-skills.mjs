#!/usr/bin/env node
/**
 * Universal Cross-Agent Skill Installer
 *
 * Installs skills from skills/<category>/<skill>/ into any major AI coding agent:
 *   claude | codex | antigravity | gemini | cursor | opencode | windsurf | agents | all
 *
 * Usage:
 *   node scripts/install-skills.mjs --list
 *   node scripts/install-skills.mjs --agent claude --all
 *   node scripts/install-skills.mjs --agent all --category video-animasi,desain-grafis
 *   node scripts/install-skills.mjs --agent antigravity --all --scope global
 *   node scripts/install-skills.mjs --agent codex --skill sulap-motion,hyperframes --scope project
 *   node scripts/install-skills.mjs --agent all --all --dry-run
 */

import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");
const SKILLS_DIR = path.join(ROOT, "skills");

const SKIP_DIRS = new Set(["node_modules", "__pycache__", ".venv", "venv", ".git", ".remotion"]);
const SKIP_FILES = new Set([".DS_Store", "Thumbs.db", "desktop.ini"]);

function parseArgs(argv) {
  const opts = {
    agent: "agents",
    scope: "global",
    mode: "copy",
    categories: [],
    skills: [],
    all: false,
    list: false,
    dryRun: false,
    targetDir: null,
    pluginName: "serbaguna-skill",
    help: false,
  };

  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--help" || a === "-h") opts.help = true;
    else if (a === "--list" || a === "-l") opts.list = true;
    else if (a === "--all" || a === "-a") opts.all = true;
    else if (a === "--dry-run") opts.dryRun = true;
    else if (a === "--agent" && argv[i + 1]) opts.agent = argv[++i].toLowerCase();
    else if (a === "--scope" && argv[i + 1]) opts.scope = argv[++i].toLowerCase();
    else if (a === "--mode" && argv[i + 1]) opts.mode = argv[++i].toLowerCase();
    else if (a === "--category" && argv[i + 1]) opts.categories.push(...argv[++i].split(",").map((s) => s.trim()).filter(Boolean));
    else if (a === "--skill" && argv[i + 1]) opts.skills.push(...argv[++i].split(",").map((s) => s.trim()).filter(Boolean));
    else if (a === "--target-dir" && argv[i + 1]) opts.targetDir = argv[++i];
    else if (a === "--plugin-name" && argv[i + 1]) opts.pluginName = argv[++i];
    else {
      console.error(`Argumen tidak dikenal: ${a}`);
      process.exit(1);
    }
  }
  return opts;
}

function printHelp() {
  console.log(`Universal Cross-Agent Skill Installer

Usage:
  node scripts/install-skills.mjs [options]

Options:
  --list                         Tampilkan semua kategori dan jumlah skill
  --agent <name>                 Target agent (comma-separated atau 'all'):
                                   claude       ~/.claude/skills  | ./.claude/skills
                                   codex        ~/.codex/skills   | ./.agents/skills
                                   antigravity  ~/.gemini/config/plugins/<plugin>/skills | ./.agents/skills
                                   gemini       ~/.gemini/skills  | ./.gemini/skills
                                   cursor       ~/.cursor/skills  | ./.cursor/skills
                                   opencode     ~/.config/opencode/skills | ./.opencode/skills
                                   windsurf     ~/.codeium/windsurf/skills | ./.windsurf/skills
                                   agents       ~/.agents/skills  | ./.agents/skills (standar universal)
                                   all          Pasang ke semua target agent di atas sekaligus
  --scope <global|project>       Lokasi pasang: home user (global, default) atau folder kerja saat ini (project)
  --all                          Pasang semua skill dari semua kategori
  --category <cat1,cat2>         Pasang semua skill di kategori tertentu
  --skill <slug1,slug2>          Pasang skill tertentu berdasarkan nama folder
  --mode <copy|link>             Salin file (copy, default & aman di Windows) atau symlink (link)
  --plugin-name <name>           Nama plugin Antigravity saat --agent antigravity --scope global
  --target-dir <path>            Override direktori tujuan secara manual
  --dry-run                      Pratinjau saja tanpa menulis file
  --help                         Tampilkan bantuan ini`);
}

function getAgentTargetDir(agent, scope, pluginName) {
  const home = os.homedir();
  const cwd = process.cwd();
  const globalMap = {
    claude: path.join(home, ".claude", "skills"),
    codex: path.join(home, ".codex", "skills"),
    antigravity: path.join(home, ".gemini", "config", "plugins", pluginName, "skills"),
    gemini: path.join(home, ".gemini", "skills"),
    cursor: path.join(home, ".cursor", "skills"),
    opencode: path.join(home, ".config", "opencode", "skills"),
    windsurf: path.join(home, ".codeium", "windsurf", "skills"),
    agents: path.join(home, ".agents", "skills"),
  };
  const projectMap = {
    claude: path.join(cwd, ".claude", "skills"),
    codex: path.join(cwd, ".agents", "skills"),
    antigravity: path.join(cwd, ".agents", "skills"),
    gemini: path.join(cwd, ".gemini", "skills"),
    cursor: path.join(cwd, ".cursor", "skills"),
    opencode: path.join(cwd, ".opencode", "skills"),
    windsurf: path.join(cwd, ".windsurf", "skills"),
    agents: path.join(cwd, ".agents", "skills"),
  };
  const map = scope === "project" ? projectMap : globalMap;
  if (!map[agent]) {
    console.error(`Agent tidak dikenal: "${agent}". Pilihan: ${Object.keys(map).join(", ")}, all`);
    process.exit(1);
  }
  return map[agent];
}

function discoverSkills() {
  if (!fs.existsSync(SKILLS_DIR)) {
    console.error(`Folder skills/ tidak ditemukan di ${ROOT}`);
    process.exit(1);
  }
  const byCategory = new Map();
  const allSkills = [];
  for (const catEntry of fs.readdirSync(SKILLS_DIR, { withFileTypes: true })) {
    if (!catEntry.isDirectory() || catEntry.name.startsWith(".")) continue;
    const cat = catEntry.name;
    const catDir = path.join(SKILLS_DIR, cat);
    const list = [];
    for (const sEntry of fs.readdirSync(catDir, { withFileTypes: true })) {
      if (!sEntry.isDirectory() || sEntry.name.startsWith(".")) continue;
      const skillDir = path.join(catDir, sEntry.name);
      const skillMd = path.join(skillDir, "SKILL.md");
      if (!fs.existsSync(skillMd)) continue;
      const info = { slug: sEntry.name, category: cat, dir: skillDir };
      list.push(info);
      allSkills.push(info);
    }
    list.sort((a, b) => a.slug.localeCompare(b.slug));
    byCategory.set(cat, list);
  }
  return { byCategory, allSkills };
}

function copyDirClean(src, dst) {
  fs.mkdirSync(dst, { recursive: true });
  for (const entry of fs.readdirSync(src, { withFileTypes: true })) {
    if (entry.isDirectory()) {
      if (SKIP_DIRS.has(entry.name)) continue;
      copyDirClean(path.join(src, entry.name), path.join(dst, entry.name));
    } else {
      if (SKIP_FILES.has(entry.name) || entry.name.endsWith(".pyc")) continue;
      fs.copyFileSync(path.join(src, entry.name), path.join(dst, entry.name));
    }
  }
}

function ensureAntigravityPluginManifest(skillsTargetDir, pluginName, dryRun) {
  const pluginDir = path.dirname(skillsTargetDir);
  const manifestPath = path.join(pluginDir, "plugin.json");
  if (fs.existsSync(manifestPath)) return;
  const manifest = {
    name: pluginName,
    displayName: pluginName
      .split("-")
      .map((w) => (w ? w[0].toUpperCase() + w.slice(1) : ""))
      .join(" "),
    description: `Koleksi skill terkurasi yang dipasang melalui scripts/install-skills.mjs dari ${path.basename(ROOT)}.`,
    version: "1.0.0",
  };
  if (dryRun) {
    console.log(`  [dry-run] create ${manifestPath}`);
  } else {
    fs.mkdirSync(pluginDir, { recursive: true });
    fs.writeFileSync(manifestPath, JSON.stringify(manifest, null, 2) + "\n", "utf8");
  }
}

function main() {
  const opts = parseArgs(process.argv.slice(2));
  if (opts.help) {
    printHelp();
    return;
  }

  const { byCategory, allSkills } = discoverSkills();

  if (opts.list) {
    console.log(`Repo: ${path.basename(ROOT)} — Total ${allSkills.length} skill dalam ${byCategory.size} kategori:\n`);
    for (const [cat, list] of [...byCategory.entries()].sort((a, b) => a[0].localeCompare(b[0]))) {
      console.log(`  ${cat.padEnd(24)} ${String(list.length).padStart(4)} skill`);
    }
    return;
  }

  let selected = [];
  if (opts.all) {
    selected = [...allSkills];
  } else {
    const wantedCats = new Set(opts.categories);
    const wantedSkills = new Set(opts.skills);
    for (const cat of wantedCats) {
      if (!byCategory.has(cat)) {
        console.error(`Kategori tidak ditemukan: "${cat}". Jalankan --list untuk melihat daftar kategori.`);
        process.exit(1);
      }
    }
    selected = allSkills.filter((s) => wantedCats.has(s.category) || wantedSkills.has(s.slug));
    for (const slug of wantedSkills) {
      if (!allSkills.some((s) => s.slug === slug)) {
        console.error(`Skill tidak ditemukan: "${slug}".`);
        process.exit(1);
      }
    }
  }

  if (selected.length === 0) {
    console.error("Tidak ada skill yang dipilih. Gunakan --all, --category <nama>, atau --skill <nama> (atau --help).");
    process.exit(1);
  }

  const targets = [];
  if (opts.targetDir) {
    targets.push({ agent: "custom", dir: path.resolve(opts.targetDir) });
  } else {
    const agentList =
      opts.agent === "all"
        ? ["claude", "codex", "antigravity", "gemini", "cursor", "opencode", "windsurf", "agents"]
        : opts.agent.split(",").map((s) => s.trim()).filter(Boolean);
    const seenDirs = new Set();
    for (const ag of agentList) {
      const dir = getAgentTargetDir(ag, opts.scope, opts.pluginName);
      if (seenDirs.has(dir)) continue;
      seenDirs.add(dir);
      targets.push({ agent: ag, dir });
    }
  }

  for (const t of targets) {
    console.log(`\nTarget [${t.agent}] (${opts.scope}, ${opts.mode}) -> ${t.dir}`);
    if (t.agent === "antigravity" && opts.scope === "global") {
      ensureAntigravityPluginManifest(t.dir, opts.pluginName, opts.dryRun);
    }
    if (!opts.dryRun) fs.mkdirSync(t.dir, { recursive: true });

    let installed = 0;
    for (const skill of selected) {
      const dst = path.join(t.dir, skill.slug);
      if (opts.dryRun) {
        installed++;
        continue;
      }
      if (fs.existsSync(dst)) {
        fs.rmSync(dst, { recursive: true, force: true });
      }
      if (opts.mode === "link") {
        fs.symlinkSync(skill.dir, dst, process.platform === "win32" ? "junction" : "dir");
      } else {
        copyDirClean(skill.dir, dst);
      }
      installed++;
    }
    console.log(`  ${opts.dryRun ? "[dry-run] akan memasang" : "✓ Terpasang"} ${installed} skill.`);
  }
}

main();
