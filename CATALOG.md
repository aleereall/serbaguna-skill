# Katalog Lengkap — Serbaguna Skill

Total **274 skill** dalam **10 kategori** (dihasilkan otomatis oleh `scripts/build-catalog.mjs`).

## Daftar Isi

- [Video & Animasi](#video-animasi) (131 skill) — Blender, 3D/WebGL, Roblox animation, motion design, Remotion, FFmpeg, AI video
- [Pengembangan Software](#pengembangan-software) (48 skill) — Coding workflow, arsitektur, testing, tooling, dan automasi
- [Produktivitas](#produktivitas) (27 skill) — Riset, catatan, dokumentasi, dan alur kerja harian
- [Desain Grafis](#desain-grafis) (20 skill) — UI/UX, aset visual, ilustrasi, dan sistem desain
- [Bisnis & Pemasaran](#bisnis-pemasaran) (10 skill) — Strategi produk, riset pasar, dan growth
- [Musik & Audio](#musik-audio) (7 skill) — Produksi audio, musik, dan pemrosesan suara
- [Game Dev](#game-dev) (5 skill) — Pengembangan game, pipeline aset, dan tooling
- [Keamanan](#keamanan) (12 skill) — Audit keamanan, hardening, dan praktik aman
- [Penulisan & Konten](#penulisan-konten) (9 skill) — Copywriting, skrip, dan alur konten
- [Lainnya](#lainnya) (5 skill) — Utilitas dan eksperimen lintas kategori

---

<a id="video-animasi"></a>
## Video & Animasi (131)

> Blender, 3D/WebGL, Roblox animation, motion design, Remotion, FFmpeg, AI video

| Skill | Deskripsi |
|---|---|
| [`3d-model-anything`](skills/video-animasi/3d-model-anything/) | Scan a room with iPhone LiDAR and rebuild it as an editable Three.js scene with an AI agent skill; needs LiDAR iPhone and Xcode. |
| [`agentic-video-versioning`](skills/video-animasi/agentic-video-versioning/) | Pola "GitHub untuk video" bagi coding agent (Claude Code, Codex, Antigravity) - setiap versi video disimpan bersama prompt, file, dan komentar feedback agar agent mempelajari… |
| [`ai-footage-cleanup-restoration`](skills/video-animasi/ai-footage-cleanup-restoration/) | Rangkaian lokal untuk membersihkan footage sebelum edit - hapus objek/watermark sendiri dengan SAM 2 + ProPainter, pisah vokal/musik dengan demucs, hapus latar dengan rembg,… |
| [`anatomy`](skills/video-animasi/anatomy/) | Build crafted, highly detailed, interactive isometric SVG figures that explain a technical idea as a real physical object (a test rig, a dial gauge, a cabinet of drawers, a p… |
| [`anatomy-film`](skills/video-animasi/anatomy-film/) | Turn an anatomy-style isometric cutaway figure into a vertical short-form explainer video (TikTok, Instagram Reels, YouTube Shorts; 1080x1920, ~30-40 s) with one uniform AI n… |
| [`anatomy-reveal`](skills/video-animasi/anatomy-reveal/) | Bangun objek fisik jadi figur anatomi isometrik + film reveal MP4 (9:16/16:9, 10 detik). Panduan saja — butuh Node 20+, Chrome, ffmpeg, ImageMagick 7 di laptop. |
| [`anime-js`](skills/video-animasi/anime-js/) | Anime.js v4: animasi CSS/SVG/DOM/objek JS dengan tween, timeline, dan stagger; MIT; alternatif ringan GSAP di halaman HyperFrames, di-drive per frame via seek. |
| [`ascii-video`](skills/video-animasi/ascii-video/) | ASCII video: convert video/audio to colored ASCII MP4/GIF. |
| [`autoclip-shorts-factory`](skills/video-animasi/autoclip-shorts-factory/) | Pipeline cepat memotong video YouTube panjang jadi klip vertikal 9:16 otomatis (AutoClip MCP, MakeMyClip, EditorVideo MCP, dan generator Shorts) siap upload ke YT/IG/TikTok/F… |
| [`babylon-js`](skills/video-animasi/babylon-js/) | Babylon.js 3D game/rendering engine for the web (WebGL2/WebGPU, physics, audio, GUI, XR). Alternative to three.js, batteries included. Guide only on this VM (needs WebGL/GPU). |
| [`beat-sync-editing`](skills/video-animasi/beat-sync-editing/) | This skill should be used when the user asks to "cut to the beat", "fix the pacing", "edit this sequence", "sync cuts to music/BPM", "add a match cut / J-cut / L-cut", "build… |
| [`blender`](skills/video-animasi/blender/) | Blender itu sendiri: modeling, rigging, animasi karakter, simulasi, render Cycles/EEVEE, ekspor GLB. Panduan saja — butuh Blender di laptop, tidak terinstall di VM ini. |
| [`blender-mcp`](skills/video-animasi/blender-mcp/) | Hubungkan coding agent ke Blender lewat MCP: buat/edit scene, objek, material, dan render dari agent. Panduan saja — butuh Blender 3.0+ di laptop. |
| [`blender-mcp-assembly-skill`](skills/video-animasi/blender-mcp-assembly-skill/) | Disiplin assembly geometri Blender via MCP: rencana sambungan dulu, konvensi ukuran, verifikasi bounds/overlap, audit akhir. Panduan saja — lapisan aturan di atas blender-mcp… |
| [`blender-mcp-bridge`](skills/video-animasi/blender-mcp-bridge/) | Server MCP Blender alternatif (HTTP streamable): 106 tool modeling/sculpting/arsitektur, record & replay sesi, Blender Studio, design rules + cek/repair mesh 3D-print, ekspor… |
| [`blender-skills`](skills/video-animasi/blender-skills/) | 28 tested Blender 5.3 agent skills: modeling, UVs, PBR, baking, rigging, animation, export (Roblox/Unity/Unreal/Godot), rendering and QA. Guide only on this VM (needs Blender… |
| [`blockframe-roblox-story`](skills/video-animasi/blockframe-roblox-story/) | End-to-end AI-directed Roblox storytelling and 3D Blender movie pipeline based on BlockFrame Academy (11 lessons). Covers viral 3-ingredient hooks, Strange-Rule + Problem + P… |
| [`camera-shakify`](skills/video-animasi/camera-shakify/) | Add-on Blender untuk camera shake dari data motion-capture asli. Kode GPL-3.0, data shake CC0. v0.5.1 perbaiki bug API Blender 5.0. Panduan saja, pakai di laptop. |
| [`cartoon-audio-short`](skills/video-animasi/cartoon-audio-short/) | Make a vertical animated cartoon short. Offers 10 ideas, writes the script, then turns the user's voiceover into a finished MP4 with music and SFX at half the voice level. Us… |
| [`cinematic-camera`](skills/video-animasi/cinematic-camera/) | Continuous-scene Remotion camera system with mandatory intake, approved-reference review, anti-neon rules, and first-pass QA. |
| [`cinetic`](skills/video-animasi/cinetic/) | Agent skill that directs cinematic launch films and update videos in Remotion or HyperFrames, with copy checks, music-led sound, and strict QA gates. |
| [`code-first-launch-film-stack`](skills/video-animasi/code-first-launch-film-stack/) | Workflow end-to-end membuat video launch komersial berbasis kode (Remotion, HyperFrames, Motionsites-AI, Three.js, anti-slop polish gates, dan FFmpeg). |
| [`coded-diorama-short`](skills/video-animasi/coded-diorama-short/) | Make a ~105 s vertical (1080x1920, 30 fps) 3D-toon "build the perfect home for X" style Short with zero video/image generation - one small diorama set built from code primiti… |
| [`color-grade-ai`](skills/video-animasi/color-grade-ai/) | Skill Claude Code: analisis frame dengan color science klasik, tulis koreksi sebagai LUT .cube untuk Resolve/Premiere/ffmpeg. MIT. Python + Ruby + ffmpeg, jalan di VM. Repo k… |
| [`comfyui`](skills/video-animasi/comfyui/) | Generate images, video, and audio via diffusion workflows. |
| [`create-logo-motion`](skills/video-animasi/create-logo-motion/) | Skill Codex/Claude open-source untuk animasi logo brand - eksplorasi konsep ImageGen, rekonstruksi path SVG yang bisa diedit, render frame-by-frame Python + FFmpeg (preview 1… |
| [`d3`](skills/video-animasi/d3/) | D3.js v7: visualisasi data kustom (scale, shape, force graph, axis) untuk grafik bergerak di Shorts edukasi; ISC; SVG-native; pakai sebagai fungsi murni dari t, jangan d3.tra… |
| [`davinci-mcp`](skills/video-animasi/davinci-mcp/) | MCP server 37 tool untuk DaVinci Resolve: beat grid, color match ke LUT .cube, loudness EBU R128, FCPXML/EDL. Apache-2.0. Butuh Resolve Free + Python 3.10+ (laptop). Repo kec… |
| [`effectcraft`](skills/video-animasi/effectcraft/) | Compositor motion graphics & VFX open-source gaya After Effects (Rust): 308 efek, Graph Editor, kamera 3D, render queue, Lottie; bisa dikendalikan agen via CLI/MCP. Alpha — p… |
| [`ffmpeg`](skills/video-animasi/ffmpeg/) | Resep baku delivery video (mux VO+SFX+musik, loudnorm, 1080x1920/1920x1080, libx264 yuv420p + faststart) dan QC ffprobe; terinstall 8.1.2 di VM. |
| [`forma`](skills/video-animasi/forma/) | Forma: engine modeling 3D headless pure-Rust (GPL-3.0) untuk prototyping prop/set blocky via bahasa Forma-Pipe; eval milidetik tanpa GPU, ekspor .glb/.stl/.obj/.step + render… |
| [`formula-film`](skills/video-animasi/formula-film/) | Make a 35-45 second vertical video (TikTok, Instagram Reels, YouTube Shorts; 1080x1920) that rips the printed label off real products and shows what is inside - every ingredi… |
| [`friction`](skills/video-animasi/friction/) | Aplikasi motion graphics 2D open-source (GPL-3.0): animasi vektor & raster untuk web dan video, timeline, graph editor, ekspresi, ekspor SVG animasi & video. v1.0 stabil — pa… |
| [`geometry-script`](skills/video-animasi/geometry-script/) | Tulis Geometry Nodes, shader, material, world, dan compositor Blender sebagai kode Python bertipe (@tree, @shader, @material, @compositor) yang di-generate jadi node tree. Bu… |
| [`gsap`](skills/video-animasi/gsap/) | GSAP timeline/tween/easing core of the HyperFrames video workflow; paused timeline + seek per frame pattern. |
| [`hairline`](skills/video-animasi/hairline/) | 33 figur garis isometrik yang merespons pointer (MIT, tanpa dependensi) + skill /hairline-create dan /hairline-adopt. Ilustrasi web, bukan video — nilai sebagai aset SVG/stil… |
| [`huashu-art-motion`](skills/video-animasi/huashu-art-motion/) | Animasi seni dengan kode: 36 gaya lukis, 9 tata bahasa explainer (Kurzgesagt/Vox/whiteboard/3Blue1Brown), breakdown referensi, gerbang anti-PPT. MIT. Butuh uv + ffmpeg + Play… |
| [`huashu-motion`](skills/video-animasi/huashu-motion/) | Skill launch film kelas komersial: 20 bahasa gerak terukur, komposer musik (notasi ABC + sampel asli), editor tunjuk-frame, check/QA gates. MIT. Butuh Node 22+ + Chrome (lapt… |
| [`hunyuan3d`](skills/video-animasi/hunyuan3d/) | Ubah gambar menjadi aset 3D (shape + tekstur) dengan model Tencent Hunyuan3D-2. Panduan saja — butuh GPU 6 GB (shape) / 16 GB (shape+tekstur). |
| [`hyperframes`](skills/video-animasi/hyperframes/) | Read first to make, edit, animate or render any video with HyperFrames (HTML rendered to video), including launch films, explainers, music videos, charts, maps, vertical clip… |
| [`kinetic-mograph-master`](skills/video-animasi/kinetic-mograph-master/) | Master playbook & engine untuk membedah video referensi, menerapkan fisika Additive Keyframe Overlapping (Null-layer estafet ala Alight Motion), dan membangun kinetic motion… |
| [`kinetic-typography`](skills/video-animasi/kinetic-typography/) | This skill should be used when the user asks to "animate a headline", "make a kinetic typography video", "do a split-text reveal", "stagger text by character/word/line", "mak… |
| [`lemo-opuscar`](skills/video-animasi/lemo-opuscar/) | Panduan produksi film pendek via Claude Opus 5.5; 1 film ~30-60 menit + token besar, docs CC BY-NC 4.0. |
| [`leomoon-lightstudio`](skills/video-animasi/leomoon-lightstudio/) | Sistem lighting studio Blender: light profile, per-lampu, light linking, export EXR HDRI. GPL-3.0, gratis penuh (Blender Market hanya donasi), dites di Blender 5.1.1. Panduan… |
| [`librosa`](skills/video-animasi/librosa/) | Analisis audio Python (tempo/beat/onset) untuk menghasilkan beats.json; CPU-only, hanya untuk video bermusik — dites jalan di VM ini via venv. |
| [`livelinkface-arkit-receiver`](skills/video-animasi/livelinkface-arkit-receiver/) | Blender add-on: streams 52 ARKit blendshapes from iPhone Live Link Face to shape keys in real time. Guide only on this VM (needs iPhone TrueDepth + Blender 4.5/5.1 on laptop). |
| [`local-ai-video-dubbing-clipping`](skills/video-animasi/local-ai-video-dubbing-clipping/) | Pipeline lokal penuh untuk voice cloning, pembersihan audio, lip-sync, terjemahan video otomatis, dan pemotongan video panjang jadi Shorts/Reels. |
| [`lottie`](skills/video-animasi/lottie/) | Render animasi After Effects/Bodymovin JSON di web (SVG/Canvas); player runtime, bukan encoder MP4 — opsional untuk Shorts. |
| [`ltx-video`](skills/video-animasi/ltx-video/) | Model AI video DiT Lightricks v0.9.x (LEGACY, diganti LTX-2/2.5): text-to-video, image-to-video, video hingga 60 detik. Panduan saja — tidak jalan di VM; model 2B distilled j… |
| [`lygia`](skills/video-animasi/lygia/) | LYGIA shader library: granular reusable functions in GLSL, HLSL, Metal, WGSL, WESL and CUDA. Guide only on this VM (shaders need a GPU to execute). Note: Prosperity License —… |
| [`lyric-code-video`](skills/video-animasi/lyric-code-video/) | Make vertical (9:16) TikTok/Reels/Shorts videos where song lyrics are typed live as code in a dark VS Code-style editor, filmed by a tilted 3D camera that follows the cursor,… |
| [`malt`](skills/video-animasi/malt/) | Framework render real-time open-source untuk stylized/NPR di Blender (BlenderMalt): toon shading, rim light, light groups, line rendering, shader GLSL + pipeline Python. Pand… |
| [`manim-video`](skills/video-animasi/manim-video/) | Manim CE animations: 3Blue1Brown math/algo videos. |
| [`map-explainer`](skills/video-animasi/map-explainer/) | Make a vertical (9:16) animated map explainer for Reels, Shorts, TikTok or X, every frame drawn by code. A satellite world map fills the frame, the camera flies between place… |
| [`matter-js`](skills/video-animasi/matter-js/) | Matter.js 0.20.0: simulasi fisika 2D rigid-body (gravitasi, tabrakan, constraint) untuk shot fisika di HyperFrames; MIT; CPU-only; step manual 1/60 dtk per frame agar determi… |
| [`mg-styles-15`](skills/video-animasi/mg-styles-15/) | 15 film motion design 10 detik, satu gaya per film, lengkap dengan prompt penuh, source code, dan rubric review 2 ronde. MIT. Butuh Node 22+ + Chrome + ffmpeg (laptop). |
| [`motion-art-direction`](skills/video-animasi/motion-art-direction/) | This skill should be used when the user asks to "direct a motion graphics video", "do creative/art direction for a video", "define a motion language", "set the tone and pacin… |
| [`motion-canvas`](skills/video-animasi/motion-canvas/) | Buat animasi video dengan kode TypeScript + editor live preview; CPU-only, sinkron voice-over. |
| [`motion-design-skill`](skills/video-animasi/motion-design-skill/) | Prinsip motion design universal untuk agen AI (LottieFiles, MIT, Markdown saja): timing, easing, koreografi, 12 prinsip Disney adaptasi UI. |
| [`motion-effects`](skills/video-animasi/motion-effects/) | Build any of 16 premium motion effects from scratch in your own brand, as one 8-second looping HTML file with window.seek(seconds) so it exports frame-exact to MP4 or GIF. In… |
| [`motion-graphics`](skills/video-animasi/motion-graphics/) | Add cached official-asset and product research preflight before reference selection and build authorization. |
| [`motion-lib`](skills/video-animasi/motion-lib/) | Library animasi open-source untuk JavaScript, React, Vue (MIT): spring, gesture, layout transition. Bukan renderer video — referensi spring/easing untuk GSAP/Remotion. |
| [`motionmaxxing`](skills/video-animasi/motionmaxxing/) | Agent skill yang mengubah video motion AI slop jadi film kelas motion designer, dengan aturan terukur dari 53 momen pro + gate otomatis G0-G5. Apache-2.0. Butuh Chrome + ffmp… |
| [`moviepy`](skills/video-animasi/moviepy/) | Potong, gabung, overlay teks/gambar, dan komposit video lewat Python; terverifikasi 2.2.1 di venv video-env VM ini (render klip tes berhasil). |
| [`musicgen`](skills/video-animasi/musicgen/) | MusicGen (AudioCraft): tulis suasana jadi BGM instrumental; kode MIT tapi WEIGHTS CC-BY-NC 4.0 = NON-KOMERSIAL, jangan untuk Shorts monetisasi; PANDUAN SAJA — butuh GPU 16GB,… |
| [`natron`](skills/video-animasi/natron/) | Compositor video node-based open-source (GPL-2.0): pipeline linear float 32-bit, manajemen warna OpenColorIO/ACES, plugin OpenFX, Curve Editor, render headless. Panduan saja,… |
| [`openbone`](skills/video-animasi/openbone/) | Animasi karakter 2D berbasis tulang + MCP (Open Bone). Panduan saja — repo sangat muda, 2D saja, audit dulu. |
| [`opentoonz`](skills/video-animasi/opentoonz/) | Animasi 2D frame-by-frame ala anime dengan OpenToonz (Xsheet, onion skin). Panduan saja — laptop, CPU-only. |
| [`openverse`](skills/video-animasi/openverse/) | Cari dan unduh SFX/ambience/musik CC dari Openverse (Freesound/Wikimedia/Jamendo) tanpa API key, dengan SOP lisensi + CREDITS.md. |
| [`p5js`](skills/video-animasi/p5js/) | p5.js sketches: gen art, shaders, interactive, 3D. |
| [`papercraft`](skills/video-animasi/papercraft/) | Build games, interactive scenes, web pages, animations and videos in a handcrafted pop-up papercraft style: cardstock pieces on hinges, soft world-tinted shadows, tilt-shift… |
| [`pillow`](skills/video-animasi/pillow/) | Buka, olah, dan simpan gambar (thumbnail, overlay teks, resize/komposit) untuk aset video; terverifikasi 11.3.0 di venv video-env VM ini. |
| [`pixelfx`](skills/video-animasi/pixelfx/) | 244 efek pixel art + skill Claude Code + data acting (wind-up, freeze on contact, recovery). Ekspor sprite sheet untuk engine apa pun. MIT, deterministik, tanpa GPU. |
| [`pixijs`](skills/video-animasi/pixijs/) | PixiJS v8: render 2D GPU (sprite, Graphics, Text, filter) untuk scene berat di halaman HyperFrames/Remotion; MIT; ticker harus di-drive manual per frame agar deterministik. |
| [`pretext`](skills/video-animasi/pretext/) | Build creative browser demos with DOM-free text layout. |
| [`psk-psa`](skills/video-animasi/psk-psa/) | Extension Blender untuk import/export mesh & animasi Unreal PSK/PSA. GPL-3.0, v9.1.3, mendukung Blender 5.0–5.3 eksplisit. Awas: aset game hasil rip bukan aset bebas. Panduan… |
| [`raea`](skills/video-animasi/raea/) | Render engine GPU: video/motion/3D/game sebagai React + TypeScript, lebih cepat dari realtime, + raea check otomatis. FSL-1.1-ALv2. EKSPERIMENTAL, butuh GPU (laptop). |
| [`rea-video`](skills/video-animasi/rea-video/) | Reverse-engineer video apa pun shot-by-shot (live/AI/3D/kode) ke format VIDEO.md + rencana remake. Apache-2.0. Analisis offline jalan di VM (ffmpeg + Python 3.10+). |
| [`react-postprocessing`](skills/video-animasi/react-postprocessing/) | Wrapper React untuk library postprocessing: Bloom, Depth of Field, Noise, Vignette di atas scene three.js/R3F. Finishing, bukan konten. Butuh three.js + R3F. |
| [`react-spring`](skills/video-animasi/react-spring/) | react-spring / @react-spring/web v10: gerakan UI fisika pegas (useSpring, useTrail, useTransition) untuk React; MIT; prototype rasa gerak untuk Remotion — render final pakai… |
| [`react-three-fiber`](skills/video-animasi/react-three-fiber/) | React renderer for three.js: build 3D scenes declaratively with JSX components, Canvas, useFrame and pointer events. Layer on top of three.js, not a replacement. Guide only o… |
| [`react-three-rapier`](skills/video-animasi/react-three-rapier/) | Wrapper React untuk physics engine Rapier (WASM): RigidBody, collider, joint. Wajib manual stepping untuk render deterministik Remotion. Butuh three.js + R3F. |
| [`reanimate`](skills/video-animasi/reanimate/) | Claude Code skill: rekam animasi web (situs/mp4/gif/Lottie), bangun ulang di kode sendiri, buktikan samanya frame-by-frame. MIT. Butuh Bun + Playwright Chromium (laptop). |
| [`reel-skills-choose-style`](skills/video-animasi/reel-skills-choose-style/) | Pick a video look from the reel-skills catalogue. Use when the user wants a vertical video but has not chosen a style, asks "what style should this be", or gives a topic and… |
| [`reel-skills-failure-log`](skills/video-animasi/reel-skills-failure-log/) | Known failures when building and rendering code-driven vertical video, each with symptom, cause and fix. Read when a render looks wrong, a preview differs from the render, or… |
| [`reel-skills-host-corner`](skills/video-animasi/reel-skills-host-corner/) | A small mascot or host character in the corner of the frame that idles, reacts and talks, layered over any style pack. Use for listicles, tool roundups and commentary where a… |
| [`reel-skills-house-rules`](skills/video-animasi/reel-skills-house-rules/) | Baseline rules for any vertical short video (Reels, Shorts, TikTok): format, safe area, captions, audio level, deterministic rendering, facts and assets. Read first, before a… |
| [`reel-skills-kit`](skills/video-animasi/reel-skills-kit/) | Runtime, local Node/Chrome/FFmpeg renderer, QA validator, starter template, and direct lookup for all 67 reel-skills vertical (9:16) video animation packs. Use when rendering… |
| [`reel-skills-qa-gate`](skills/video-animasi/reel-skills-qa-gate/) | Final check before a vertical video is called done. Runs an automatic probe (format, loudness, frozen picture, black frames) and a short manual checklist (safe area, clipped… |
| [`reel-skills-word-highlight-caption`](skills/video-animasi/reel-skills-word-highlight-caption/) | Karaoke-style captions that highlight the spoken word, built from word timestamps. Use for any vertical video with a voice-over. Includes a tested helper (kit/word-captions.j… |
| [`reference-to-motion`](skills/video-animasi/reference-to-motion/) | Turn references you admire into a scene-by-scene Claude Motion prompt for your own topic and brand. Takes a video for the moves (screenshots, frames or a contact sheet of a r… |
| [`remotion`](skills/video-animasi/remotion/) | Programmatic video with React: frame-pure compositions, Studio, render. Guide only on this VM (needs Node + headless Chromium). |
| [`remotion-best-practices`](skills/video-animasi/remotion-best-practices/) | Router for all Remotion skills |
| [`remotion-skills`](skills/video-animasi/remotion-skills/) | Kumpulan resmi 14 skill Remotion (create, markup, studio, render, captions, maps, dst). Video sebagai kode React; render butuh Node + headless Chromium. |
| [`reverse-any-video`](skills/video-animasi/reverse-any-video/) | Rebuild any video file as an editable HyperFrames project - motion graphics, talking heads, live action or AI-generated footage - checked against the original frame by frame.… |
| [`rife`](skills/video-animasi/rife/) | RIFE (ECCV 2022): tebak frame di antara frame asli untuk 60fps/slowmo halus; MIT; PANDUAN SAJA — butuh GPU + PyTorch/CUDA dan model dari Google Drive, tidak jalan di VM ini. |
| [`roblox-animation`](skills/video-animasi/roblox-animation/) | Animasi Roblox praktis: Shorts blocky R6 di Blender 5.3 (rig, proporsi, wajah/ekspresi, workflow capybluh), animasi in-game di Studio (Animator, KeyframeSequence, FBX, AJU),… |
| [`roblox-blender-animation`](skills/video-animasi/roblox-blender-animation/) | Pipeline produksi animasi karakter Roblox lewat Blender end to end: story/shotlist, modeling R15, rigging & skinning, animasi, export ke Studio (.rbxanim/FBX), publish asset… |
| [`roblox-blender-video`](skills/video-animasi/roblox-blender-video/) | Pipeline produksi video animasi 3D Roblox lewat Blender end to end: konsep & hook, storyboard, shot list, karakter Roblox ke Blender, akting, kamera, lighting EEVEE/Cycles, r… |
| [`short-video-content`](skills/video-animasi/short-video-content/) | Alur membuat konten video pendek (YouTube Shorts, TikTok, Reels) dari riset ide & audiens, hook 2 detik pertama, struktur naskah, pemilihan jalur produksi, editing & audio, s… |
| [`spring-bones`](skills/video-animasi/spring-bones/) | Add-on Blender alpha untuk efek pegas dinamis di pose bone (posisi + rotasi, collision, axis lock). Bukti 5.x: commit 'Updated to Blender 5x' Mar 2026. Tanpa lisensi — pakai… |
| [`stickman-video-director`](skills/video-animasi/stickman-video-director/) | Panduan workflow video animasi stickman via AI agent; butuh budget Google Flow/API + langganan agent, 16 style. |
| [`story-studio-gratis`](skills/video-animasi/story-studio-gratis/) | Studio video cerita gratis ala aplikasi 1-klik — dari satu ide jadi naskah, storyboard, voiceover Indonesia, video animasi vertikal 9:16 (atau thumbnail 16:9), judul/deskrips… |
| [`sulap-motion`](skills/video-animasi/sulap-motion/) | Skill pembuat video motion graphic lewat percakapan — iklan dan promo produk, opener, intro atau outro kanal, bumper, kinetic typography, demo aplikasi/SaaS, serta video expl… |
| [`sverchok`](skills/video-animasi/sverchok/) | Add-on Blender parametric modeling 600+ node (visual programming geometri). GPL-3.0, 2.591 stars, dukungan 5.2+ (Nov 2026). Bukan tool karakter — untuk prop & set prosedural.… |
| [`synfig-studio`](skills/video-animasi/synfig-studio/) | Animasi 2D vector dengan tweening dan bone rigging di Synfig Studio. Panduan saja — laptop, CPU-only. |
| [`taste-skill`](skills/video-animasi/taste-skill/) | Agent skill that builds professional company websites at figma.com/x.ai level: one design system, real photos and product UI, browser checker and finish gate. Guide only on t… |
| [`teardown`](skills/video-animasi/teardown/) | Build an interactive 3D simulator of a real machine (engine, landing gear, linkage) as one offline HTML page with live panels, cutaways and an auto tour, then record it frame… |
| [`three-js`](skills/video-animasi/three-js/) | Library 3D fondasi untuk scene, kamera, dan camera move di web/Remotion. MIT. Dipakai di claude-animated-shorts. |
| [`three-quarks`](skills/video-animasi/three-quarks/) | three.js particle system and VFX: sparks, smoke, trails, explosions. Guide only on this VM (needs WebGL/GPU). |
| [`threert`](skills/video-animasi/threert/) | Hardware ray-traced three.js: real-time path tracer (Rust + wgpu) behind a three.js-style API. Guide only on this VM (needs GPU with ray tracing, macOS/iOS client or build fr… |
| [`tissue`](skills/video-animasi/tissue/) | Add-on Blender untuk tessellate, dual mesh, dan reaction-diffusion (ornamen & pola organik di atas mesh). GPL-3.0, test suite jalan di Blender 5.0–5.2 + beta. Panduan saja, p… |
| [`tone-js`](skills/video-animasi/tone-js/) | Tone.js v15: framework Web Audio (synth, sampler, efek, Transport) untuk jingle/SFX/BGM prosedural; MIT; render offline via Tone.Offline() ke WAV lalu mux dengan FFmpeg — jan… |
| [`touchdesigner-mcp`](skills/video-animasi/touchdesigner-mcp/) | Control TouchDesigner via twozero MCP. |
| [`trellis-2`](skills/video-animasi/trellis-2/) | Generate aset 3D detail dari gambar/teks dengan model Microsoft TRELLIS.2. Panduan saja — butuh GPU ≥24 GB VRAM, Linux-only. |
| [`triposr`](skills/video-animasi/triposr/) | Ubah satu gambar menjadi model 3D dengan cepat memakai TripoSR (VAST-AI). Panduan saja — butuh GPU 6 GB lokal, atau coba HF Space dulu. |
| [`tweakpane`](skills/video-animasi/tweakpane/) | Compact GUI for fine-tuning scene parameters live in the browser preview; remove before final render. |
| [`ucupaint`](skills/video-animasi/ucupaint/) | Add-on Blender untuk texture layers, baking, decal, UDIM, dan VDM. GPL-3.0, 2.357 stars, aktif (Nov 2026) dengan perbaikan eksplisit Blender 5.3. Panduan saja, pakai di lapto… |
| [`unattended-video-editing-room`](skills/video-animasi/unattended-video-editing-room/) | Pipeline post-production lokal otomatis untuk potong jeda sunyi, caption per kata, deteksi scene, inspeksi frame visual, dan ekspor lewat OTIO/NLE MCP/FFmpeg. |
| [`unirig`](skills/video-animasi/unirig/) | Auto-rigging karakter 3D (skeleton + skinning weights) dengan model UniRig (VAST-AI). Panduan saja — butuh GPU CUDA ≥8 GB VRAM. |
| [`uvgami`](skills/video-animasi/uvgami/) | Add-on Blender untuk auto UV unwrap (OptCuts, xatlas, PartUV). GPL-3.0, CI diuji di Blender 5.3. Peringatan: PartUV tidak boleh dipakai komersial (lisensi NVIDIA). Panduan sa… |
| [`vid2anim`](skills/video-animasi/vid2anim/) | Open-source video-to-3D-animation: MediaPipe/DWPose/GVHMR pose estimation retargeted to Mixamo/VRM/Rigify rigs, Blender add-on + CLI. Guide only on this VM (needs Python 3.10… |
| [`video-agent-skills`](skills/video-animasi/video-agent-skills/) | Plugin Claude Code open-source (Melvynx/video-agent-skills) untuk Shorts & Reels - skrip/hook, edit klip pendek, caption, transisi, penataan B-roll, dan workflow yang bisa di… |
| [`video-encoding-quality`](skills/video-animasi/video-encoding-quality/) | Kualitas akhir terukur: skor VMAF (Netflix) untuk menilai encode vs master, dan SVT-AV1 untuk encode AV1 kualitas tertinggi sebelum upload. Panduan saja, ukur & encode di lap… |
| [`video-motion-graphics`](skills/video-animasi/video-motion-graphics/) | Use when creating After Effects compositions, Premiere Pro motion, video titles, explainer videos, or broadcast motion graphics. |
| [`video-production-playbook`](skills/video-animasi/video-production-playbook/) | Alur kerja membuat video dengan agen AI tanpa prompt gacha: pilih jalur generatif atau kode, pecah per segmen 10 detik dengan frame terakhir, ubah satu variabel per iterasi,… |
| [`video-shotcraft`](skills/video-animasi/video-shotcraft/) | Skill promo sinematik: storyboard dari 124 kartu resep shot (150 shot), animasi Remotion, beat sync, sound design, frame QA, Motion Workbench. Apache-2.0. Butuh Node + Remoti… |
| [`video-use`](skills/video-animasi/video-use/) | Edit video lewat percakapan: transkrip ElevenLabs Scribe jadi EDL, render ffmpeg, self-eval tiap cut; butuh API key ElevenLabs berbayar. |
| [`vork`](skills/video-animasi/vork/) | Engine 3D/VFX headless yang dijalankan agen via kode scene; butuh GPU ray-tracing atau cloud, lisensi preview bukan open source. |
| [`wan-2-1`](skills/video-animasi/wan-2-1/) | Model AI video open-source Alibaba: text-to-video, image-to-video, first-last-frame, VACE. Panduan saja — tidak jalan di VM; di laptop RTX 3050 8 GB hanya realistis model 1.3… |
| [`wiggle-bones`](skills/video-animasi/wiggle-bones/) | Blender add-on: springy bone physics for secondary motion (hair, tails, straps, accessories) with pinning, collision and one-click bake. Guide only on this VM (needs Blender… |

<a id="pengembangan-software"></a>
## Pengembangan Software (48)

> Coding workflow, arsitektur, testing, tooling, dan automasi

| Skill | Deskripsi |
|---|---|
| [`aider`](skills/pengembangan-software/aider/) | Edit kode bareng AI dari terminal (CLI pair programming, git-centric): install aider-chat, atur API key LLM, dan review diff sebelum commit. |
| [`browser-use`](skills/pengembangan-software/browser-use/) | Run an AI agent in a real browser with Browser Use, using the cloud agent or a local browser with your own model. |
| [`claude-code`](skills/pengembangan-software/claude-code/) | Delegate coding to Claude Code CLI (features, PRs). |
| [`codebase-inspection`](skills/pengembangan-software/codebase-inspection/) | Inspect codebases w/ pygount: LOC, languages, ratios. |
| [`codex`](skills/pengembangan-software/codex/) | Delegate coding to OpenAI Codex CLI (features, PRs). |
| [`cognee`](skills/pengembangan-software/cognee/) | Panduan saja: memori jangka panjang agen AI, full install berat. Cek dulu integrasi Cognee di skill hermes-agent sebelum install terpisah. Pilih satu dari tiga memory/RAG. |
| [`computer-use`](skills/pengembangan-software/computer-use/) | 'Drive the user''s desktop in the background — clicking, typing, |
| [`crawl4ai`](skills/pengembangan-software/crawl4ai/) | Ubah website jadi Markdown siap dibaca LLM; panduan saja di VM ini (butuh browser + Docker opsional). |
| [`cua`](skills/pengembangan-software/cua/) | Give agents full desktops and sandboxes with Cua Spaces, Cua Driver, Lume, and the Cua SDK, and choose the right part for the machine in front of you. |
| [`dogfood`](skills/pengembangan-software/dogfood/) | Exploratory QA of web apps: find bugs, evidence, reports. |
| [`duckdb`](skills/pengembangan-software/duckdb/) | Database analitik in-process tanpa server: query CSV, JSON, Parquet, dan Excel langsung dengan SQL lewat CLI atau Python. |
| [`evaluating-llms-harness`](skills/pengembangan-software/evaluating-llms-harness/) | lm-eval-harness: benchmark LLMs (MMLU, GSM8K, etc.). |
| [`github-auth`](skills/pengembangan-software/github-auth/) | GitHub auth setup: HTTPS tokens, SSH keys, gh CLI login. |
| [`github-code-review`](skills/pengembangan-software/github-code-review/) | Review PRs: diffs, inline comments via gh or REST. |
| [`github-issues`](skills/pengembangan-software/github-issues/) | Create, triage, label, assign GitHub issues via gh or REST. |
| [`github-pr-workflow`](skills/pengembangan-software/github-pr-workflow/) | GitHub PR lifecycle: branch, commit, open, CI, merge. |
| [`github-repo-management`](skills/pengembangan-software/github-repo-management/) | Clone/create/fork repos; manage remotes, releases. |
| [`graphiti`](skills/pengembangan-software/graphiti/) | Panduan saja: knowledge graph temporal untuk memori agen, butuh Neo4j/FalkorDB + LLM. Pilih satu dari tiga memory/RAG: Graphiti ATAU LightRAG ATAU Cognee. |
| [`hermes-agent`](skills/pengembangan-software/hermes-agent/) | Use, configure, theme, extend, and orchestrate Hermes Agent. |
| [`hermes-agent-skill-authoring`](skills/pengembangan-software/hermes-agent-skill-authoring/) | Author in-repo SKILL.md files: frontmatter and structure. |
| [`hermes-messaging-gateway`](skills/pengembangan-software/hermes-messaging-gateway/) | Set up or debug a Hermes messaging-gateway connection. |
| [`hermes-telegram-gateway`](skills/pengembangan-software/hermes-telegram-gateway/) | Connect Hermes to Telegram as a bot. |
| [`huggingface-hub`](skills/pengembangan-software/huggingface-hub/) | HuggingFace hf CLI: search/download/upload models, datasets. |
| [`inspecting-hermes-desktop-dom`](skills/pengembangan-software/inspecting-hermes-desktop-dom/) | Read the live Hermes desktop DOM/CSS over CDP. |
| [`lightrag`](skills/pengembangan-software/lightrag/) | Panduan saja: RAG dokumen + knowledge graph, full install berat. Wajib HOST=127.0.0.1 atau LIGHTRAG_API_KEY — server default bind 0.0.0.0 tanpa auth. Pilih satu dari tiga mem… |
| [`llama-cpp`](skills/pengembangan-software/llama-cpp/) | llama.cpp local GGUF inference + HF Hub model discovery. |
| [`monid`](skills/pengembangan-software/monid/) | Satu API key + satu saldo untuk 4.400+ endpoint data/AI berbayar (scraping, search, enrichment, sosmed, on-chain, generate media), bayar per panggilan via CLI monid discover/… |
| [`node-inspect-debugger`](skills/pengembangan-software/node-inspect-debugger/) | Debug Node.js via --inspect + Chrome DevTools Protocol CLI. |
| [`node-red`](skills/pengembangan-software/node-red/) | Automation low-code berbasis flow visual; wajib adminAuth sebelum expose ke internet. |
| [`opencode`](skills/pengembangan-software/opencode/) | Delegate coding to OpenCode CLI (features, PR review). |
| [`plan`](skills/pengembangan-software/plan/) | Write a markdown plan to .hermes/plans/; no execution. |
| [`playwright-mcp`](skills/pengembangan-software/playwright-mcp/) | Drive a real browser through the Playwright MCP server using accessibility snapshots, for deterministic web automation and testing. |
| [`pocketbase`](skills/pengembangan-software/pocketbase/) | Panduan saja: backend single-file SQLite + auth. Repo GitHub diarsip dan pindah host yang belum diaudit — jangan clone/install sebelum audit. Pilih satu backend: Supabase ATA… |
| [`python-debugpy`](skills/pengembangan-software/python-debugpy/) | Debug Python: pdb REPL + debugpy remote (DAP). |
| [`qdrant`](skills/pengembangan-software/qdrant/) | Vector database open source untuk pencarian semantik dan RAG: jalan di laptop (bukan VM ini), koleksi kecil, matikan telemetri, jangan expose tanpa auth. |
| [`requesting-code-review`](skills/pengembangan-software/requesting-code-review/) | Pre-commit review: security scan, quality gates, auto-fix. |
| [`scrapling`](skills/pengembangan-software/scrapling/) | Scraping website dinamis dengan output Markdown bersih; panduan saja di VM ini. |
| [`searxng`](skills/pengembangan-software/searxng/) | Mesin pencari self-host yang menggabungkan banyak sumber tanpa tracking; panduan saja di VM ini. |
| [`serving-llms-vllm`](skills/pengembangan-software/serving-llms-vllm/) | vLLM: high-throughput LLM serving, OpenAI API, quantization. |
| [`simplify-code`](skills/pengembangan-software/simplify-code/) | Parallel 4-agent cleanup of recent code changes. |
| [`spike`](skills/pengembangan-software/spike/) | Throwaway experiments to validate an idea before build. |
| [`stagehand`](skills/pengembangan-software/stagehand/) | Extract structured data and drive web pages with Stagehand using observe, act, and extract in TypeScript, Python, or Go. |
| [`supabase`](skills/pengembangan-software/supabase/) | Backend Postgres + auth + storage lewat Supabase Cloud (bukan self-host): setup project, client, dan RLS dari hari pertama. Jangan tulis service_role key di mana pun. |
| [`systematic-debugging`](skills/pengembangan-software/systematic-debugging/) | 4-phase root cause debugging: understand bugs before fixing. |
| [`test-driven-development`](skills/pengembangan-software/test-driven-development/) | TDD: enforce RED-GREEN-REFACTOR, tests before code. |
| [`weights-and-biases`](skills/pengembangan-software/weights-and-biases/) | W&B: log ML experiments, sweeps, model registry, dashboards. |
| [`windmill`](skills/pengembangan-software/windmill/) | Script Python/TypeScript jadi API, jadwal, dan workflow. Panduan saja; AGPLv3, berat, butuh Docker+DB. |
| [`windows-mcp`](skills/pengembangan-software/windows-mcp/) | Drive a Windows 10 or 11 desktop from an AI agent with Windows-MCP, for UI automation, app control, and QA on the user's own Windows machine. |

<a id="produktivitas"></a>
## Produktivitas (27)

> Riset, catatan, dokumentasi, dan alur kerja harian

| Skill | Deskripsi |
|---|---|
| [`activepieces`](skills/produktivitas/activepieces/) | Sambung aplikasi/webhook/MCP jadi workflow otomatis. Panduan saja; butuh DB/queue, cek LICENSE dulu. |
| [`airtable`](skills/produktivitas/airtable/) | Airtable REST API via curl. Records CRUD, filters, upserts. |
| [`apple-notes`](skills/produktivitas/apple-notes/) | Manage Apple Notes via memo CLI: create, search, edit. |
| [`apple-reminders`](skills/produktivitas/apple-reminders/) | Apple Reminders via remindctl: add, list, complete. |
| [`archivebox`](skills/produktivitas/archivebox/) | Arsip halaman web lengkap untuk referensi jangka panjang; panduan saja di VM ini (disk bloat). |
| [`blogwatcher`](skills/produktivitas/blogwatcher/) | Monitor blogs and RSS/Atom feeds via blogwatcher-cli tool. |
| [`changedetection-io`](skills/produktivitas/changedetection-io/) | Dapat notifikasi tiap halaman web berubah; pantau halaman bounty, docs, dan harga (mode HTML statis). |
| [`docling`](skills/produktivitas/docling/) | Konversi PDF/DOCX/PPTX ke Markdown/JSON terstruktur (tabel ikut kebaca). Panduan saja, butuh RAM 2-8 GB. |
| [`document-to-action-items`](skills/produktivitas/document-to-action-items/) | Extract cited obligations, deadlines, tasks from documents. |
| [`docx`](skills/produktivitas/docx/) | Create, read, edit Word .docx documents and templates. |
| [`google-workspace`](skills/produktivitas/google-workspace/) | Gmail, Calendar, Drive, Docs, Sheets via gws CLI or Python. |
| [`himalaya`](skills/produktivitas/himalaya/) | Himalaya CLI: IMAP/SMTP email from terminal. |
| [`huginn`](skills/produktivitas/huginn/) | Agen yang memantau sumber lalu bertindak sendiri (email, webhook). Panduan saja; Ruby+DB, ganti login default. |
| [`imessage`](skills/produktivitas/imessage/) | Send and receive iMessages/SMS via the imsg CLI on macOS. |
| [`maps`](skills/produktivitas/maps/) | Geocode, POIs, routes, timezones via OpenStreetMap/OSRM. |
| [`marp`](skills/produktivitas/marp/) | Ubah Markdown jadi slide HTML/PDF/PPTX dengan Marp CLI. |
| [`mermaid-cli`](skills/produktivitas/mermaid-cli/) | Render diagram Mermaid (flowchart, sequence, ERD) jadi SVG/PNG/PDF via CLI. |
| [`mineru`](skills/produktivitas/mineru/) | Konversi PDF kompleks (rumus, tabel) ke Markdown/JSON. Panduan saja; lisensi bersyarat + telemetri on by-default. |
| [`nano-pdf`](skills/produktivitas/nano-pdf/) | Edit text in existing PDFs via natural-language prompts. |
| [`notion`](skills/produktivitas/notion/) | Notion API + ntn CLI: pages, databases, markdown, Workers. |
| [`obsidian`](skills/produktivitas/obsidian/) | Read, search, create, and edit notes in the Obsidian vault. |
| [`ocr-and-documents`](skills/produktivitas/ocr-and-documents/) | Extract text from PDFs/scans (pymupdf, marker-pdf). |
| [`pdf`](skills/produktivitas/pdf/) | Create, merge, split, fill, and secure PDF files. |
| [`powerpoint`](skills/produktivitas/powerpoint/) | Create, read, edit .pptx decks, slides, notes, templates. |
| [`slidev`](skills/produktivitas/slidev/) | Presentasi interaktif dari Markdown + Vue; export PDF butuh Playwright-Chromium. Panduan saja. |
| [`teams-meeting-pipeline`](skills/produktivitas/teams-meeting-pipeline/) | Teams meeting summaries, job replay, Graph subscriptions. |
| [`xlsx`](skills/produktivitas/xlsx/) | Create, read, edit Excel .xlsx spreadsheets and CSVs. |

<a id="desain-grafis"></a>
## Desain Grafis (20)

> UI/UX, aset visual, ilustrasi, dan sistem desain

| Skill | Deskripsi |
|---|---|
| [`architecture-diagram`](skills/desain-grafis/architecture-diagram/) | Dark-themed SVG architecture/cloud/infra diagrams as HTML. |
| [`ascii-art`](skills/desain-grafis/ascii-art/) | ASCII art: pyfiglet, cowsay, boxes, image-to-ascii. |
| [`baoyu-infographic`](skills/desain-grafis/baoyu-infographic/) | Infographics: 21 layouts x 21 styles (信息图, 可视化). |
| [`brand-intake`](skills/desain-grafis/brand-intake/) | The setup step every other skill in this pack reads. A short interview plus 3 to 5 reference frames becomes two files in your project, brand.md (who you are, what you sell, y… |
| [`claude-design`](skills/desain-grafis/claude-design/) | Design one-off HTML artifacts (landing, deck, prototype). |
| [`design-md`](skills/desain-grafis/design-md/) | Author/validate/export Google's DESIGN.md token spec files. |
| [`excalidraw`](skills/desain-grafis/excalidraw/) | Hand-drawn Excalidraw JSON diagrams (arch, flow, seq). |
| [`hallmark`](skills/desain-grafis/hallmark/) | Skill desain yang membangun halaman dari 50 tema material dan melinting hasil di browser nyata agar tidak terlihat hasil AI. |
| [`impeccable`](skills/desain-grafis/impeccable/) | Perintah desain, critique, audit, dan detektor AI slop deterministik untuk agen coding; tanpa API key. |
| [`krita-ai-diffusion`](skills/desain-grafis/krita-ai-diffusion/) | Panduan plugin generasi gambar AI di Krita + ComfyUI; butuh GPU >=6 GB VRAM, tidak jalan di VM ini. |
| [`magic-ui`](skills/desain-grafis/magic-ui/) | Library komponen UI animasi via registry shadcn: marquee, bento-grid, globe, blur-fade, shiny-button, dan 17 komponen lain untuk React/Next.js + Tailwind. |
| [`openscad`](skills/desain-grafis/openscad/) | Buat model 3D parametrik untuk 3D print dengan menulis script CAD di OpenSCAD. Panduan saja — laptop, bukan untuk Roblox. |
| [`popular-web-designs`](skills/desain-grafis/popular-web-designs/) | 54 real design systems (Stripe, Linear, Vercel) as HTML/CSS. |
| [`rembg`](skills/desain-grafis/rembg/) | Hapus background gambar via CLI/library Python di CPU; wajib pakai model u2netp atau isnet-general-use (aman komersial). |
| [`rough`](skills/desain-grafis/rough/) | Tiny MIT library that draws any shape in a sketchy hand-drawn style on Canvas or SVG; the sketchbook look for diagrams and doodles. |
| [`sam-2`](skills/desain-grafis/sam-2/) | Panduan segmentasi objek gambar/video Meta SAM 2; butuh GPU, tidak jalan di VM ini. |
| [`sketch`](skills/desain-grafis/sketch/) | Throwaway HTML mockups: 2-3 design variants to compare. |
| [`tldraw`](skills/desain-grafis/tldraw/) | React SDK for infinite-canvas whiteboards and storyboards; free for development only, production needs a paid license key. |
| [`ui-ux-pro-max`](skills/desain-grafis/ui-ux-pro-max/) | Skill desain berbasis data: generator design system dari 194 aturan industri, 80 gaya UI, 194 palet, 74 pasangan font; CLI uipro + search script Python. |
| [`upscayl`](skills/desain-grafis/upscayl/) | Panduan aplikasi desktop upscale gambar AI; wajib GPU Vulkan, tidak jalan di VM ini. |

<a id="bisnis-pemasaran"></a>
## Bisnis & Pemasaran (10)

> Strategi produk, riset pasar, dan growth

| Skill | Deskripsi |
|---|---|
| [`creator-outlier-research`](skills/bisnis-pemasaran/creator-outlier-research/) | Riset sistematis konten outlier berkinerja tinggi, pola format viral, dan mining kolom komentar lintas YouTube, TikTok, Instagram, Facebook, dan Reddit. |
| [`multi-platform-creator-distribution`](skills/bisnis-pemasaran/multi-platform-creator-distribution/) | Sistem distribusi 1 topik pilar menjadi 1 video YouTube panjang + 12-14 klip pendek lintas YT Shorts, TikTok, IG Reels, dan FB Reels lewat API resmi atau Mixpost. |
| [`openmagpie`](skills/bisnis-pemasaran/openmagpie/) | Social listening lintas platform (self-host, butuh Docker + LLM); proyek sangat muda; panduan saja. |
| [`praw`](skills/bisnis-pemasaran/praw/) | Baca post dan komentar Reddit lewat API resmi (OAuth) untuk riset non-komersial. |
| [`trendradar`](skills/bisnis-pemasaran/trendradar/) | Pantau trending dan RSS dengan notifikasi Telegram; fokus platform China; panduan saja di VM ini. |
| [`xurl`](skills/bisnis-pemasaran/xurl/) | X/Twitter via xurl CLI: raw post search, posting, DM, media. |
| [`youtube-content`](skills/bisnis-pemasaran/youtube-content/) | YouTube transcripts to summaries, threads, blogs. |
| [`youtube-outlier-daily-monitor`](skills/bisnis-pemasaran/youtube-outlier-daily-monitor/) | Agent harian yang memantau 20-30 channel niche lewat YouTube Data API v3, menghitung skor outlier (views vs median channel), mengumpulkan referensi thumbnail, dan mengirim id… |
| [`youtube-transcript-api`](skills/bisnis-pemasaran/youtube-transcript-api/) | Ambil transcript YouTube tanpa download video, tanpa API key, untuk riset dan ringkasan konten. |
| [`yt-dlp`](skills/bisnis-pemasaran/yt-dlp/) | Download video, audio, subtitle, dan metadata dari YouTube dan ratusan situs lain via CLI ringan. |

<a id="musik-audio"></a>
## Musik & Audio (7)

> Produksi audio, musik, dan pemrosesan suara

| Skill | Deskripsi |
|---|---|
| [`ace-step`](skills/musik-audio/ace-step/) | Panduan text-to-music open-source; butuh CUDA GPU, tidak jalan di VM ini. |
| [`demucs`](skills/musik-audio/demucs/) | Panduan pemisah stem audio Meta (vokal, drum, bass, other); torch, maintenance melambat, butuh mesin kuat. |
| [`kokoro`](skills/musik-audio/kokoro/) | TTS open-source 82M parameter, CPU, Apache 2.0; HANYA voice-over Bahasa Inggris, Bahasa Indonesia tidak didukung. |
| [`songsee`](skills/musik-audio/songsee/) | Audio spectrograms/features (mel, chroma, MFCC) via CLI. |
| [`songwriting-and-ai-music`](skills/musik-audio/songwriting-and-ai-music/) | Songwriting craft and Suno AI music prompts. |
| [`voicestudio`](skills/musik-audio/voicestudio/) | Studio suara open-source yang jalan di perangkat sendiri: text-to-speech, voice cloning, voice design, dubbing video, transkripsi, dan server MCP untuk agen. Perlu GPU untuk… |
| [`whisperx`](skills/musik-audio/whisperx/) | Transkripsi otomatis dengan alignment per kata (model tiny/base CPU int8); verifikasi dulu alignment Bahasa Indonesia. |

<a id="game-dev"></a>
## Game Dev (5)

> Pengembangan game, pipeline aset, dan tooling

| Skill | Deskripsi |
|---|---|
| [`glade-mcp`](skills/game-dev/glade-mcp/) | Agent edit scene, script, physics, dan build game Unity atau Godot lewat MCP (Glade). Panduan saja — repo sangat muda, audit dulu. |
| [`godot-mcp`](skills/game-dev/godot-mcp/) | Hubungkan coding agent ke Godot Engine lewat MCP. Panduan saja — build dari source, jangan via npx (npm 0.1.1 tanpa fix keamanan issue #95). |
| [`meshoptimizer`](skills/game-dev/meshoptimizer/) | Library optimasi mesh C/C++ (MIT): vertex cache/overdraw/fetch, kuantisasi, kompresi, simplifikasi, LOD; jalur praktis gltfpack untuk optimasi file glTF/GLB hasil ekspor Blen… |
| [`pixelorama`](skills/game-dev/pixelorama/) | Gambar pixel art, animasi sprite, dan export sprite sheet untuk game dengan Pixelorama. Laptop, CPU-only, tanpa GPU. |
| [`unity-mcp`](skills/game-dev/unity-mcp/) | Hubungkan coding agent ke Unity lewat MCP: edit scene, script, dan proyek. Panduan saja — laptop + Unity, pin commit/tag (default beta). |

<a id="keamanan"></a>
## Keamanan (12)

> Audit keamanan, hardening, dan praktik aman

| Skill | Deskripsi |
|---|---|
| [`agent-skill-supply-chain-vetting`](skills/keamanan/agent-skill-supply-chain-vetting/) | Periksa skill/plugin/MCP agent dari internet sebelum dipercaya (NVIDIA SkillSpector), lalu pasang guardrail perintah destruktif (Safety Net) dan auto-approve bash yang aman (… |
| [`agentic-bug-hunter-workflow`](skills/keamanan/agentic-bug-hunter-workflow/) | Metodologi bug bounty 5 fase ketat (Scope Lock, Recon, Targeted Hunt, Validation, CVSS/PoC Report) untuk riset keamanan yang sah/authorized. |
| [`amass`](skills/keamanan/amass/) | Petakan subdomain dan infrastruktur sebuah domain (mode pasif dulu) untuk recon bug bounty in-scope. |
| [`anti-slop-security-triage`](skills/keamanan/anti-slop-security-triage/) | Skill verifikasi berlapis untuk menyaring false positive scanner AI, memvalidasi root cause di kode, dan memastikan hanya temuan terverifikasi yang dilaporkan. |
| [`authorized-ai-pentest-roe`](skills/keamanan/authorized-ai-pentest-roe/) | Panduan memilih dan menjalankan framework AI pentest open-source (Strix, Shannon, PentAGI, Decepticon) secara etis - Rules of Engagement tertulis, persetujuan operator per ak… |
| [`bug-bounty-environment-setup`](skills/keamanan/bug-bounty-environment-setup/) | Set up a full Web3 & recon bug bounty research environment. |
| [`bug-bounty-latest`](skills/keamanan/bug-bounty-latest/) | Use when hunting bugs or learning attack vectors. |
| [`cloudflare-security-audit-skill`](skills/keamanan/cloudflare-security-audit-skill/) | Skill audit keamanan multi-fase dari Cloudflare untuk coding agent (Claude Code/Codex/Antigravity) - petakan arsitektur, kirim hunting agent per kelas bug, verifikasi ulang d… |
| [`pr-appsec-verification-loop`](skills/keamanan/pr-appsec-verification-loop/) | Alur audit keamanan otomatis di setiap Pull Request (SAST, secret scan, dependency/IaC, API fuzzing, dan laporan untested surface sebelum merge). |
| [`sandboxed-multi-agent-security-assessment`](skills/keamanan/sandboxed-multi-agent-security-assessment/) | Arsitektur asesmen keamanan multi-agent terisolasi (Planner + Worker sandbox, shared knowledge graph, dan checklist domain terstruktur untuk pengujian authorized). |
| [`spiderfoot`](skills/keamanan/spiderfoot/) | Kumpulkan data OSINT otomatis dari banyak sumber; panduan saja (v4.0 dari 2022); modul aktif hanya in-scope. |
| [`webcheck`](skills/keamanan/webcheck/) | Cek DNS, SSL, hosting, dan header keamanan sebuah website lewat layanan hosted, untuk recon awal. |

<a id="penulisan-konten"></a>
## Penulisan & Konten (9)

> Copywriting, skrip, dan alur konten

| Skill | Deskripsi |
|---|---|
| [`arxiv`](skills/penulisan-konten/arxiv/) | Search arXiv papers by keyword, author, category, or ID. |
| [`grounded-citations`](skills/penulisan-konten/grounded-citations/) | Ground answers and documents in cited, verifiable sources. |
| [`humanizer`](skills/penulisan-konten/humanizer/) | Humanize text: strip AI-isms and add real voice. |
| [`llm-wiki`](skills/penulisan-konten/llm-wiki/) | Karpathy's LLM Wiki: build/query interlinked markdown KB. |
| [`research-paper-writing`](skills/penulisan-konten/research-paper-writing/) | Write ML papers for NeurIPS/ICML/ICLR: design→submit. |
| [`short-form-hook-scoring`](skills/penulisan-konten/short-form-hook-scoring/) | Skill menyusun hook 3 detik, membersihkan gaya bahasa AI-slop, memilih hashtag terarah, dan memberi skor 0-100 sebelum upload ke TikTok, IG Reels, YT Shorts, dan FB Reels. |
| [`tutorial-to-editing-skill`](skills/penulisan-konten/tutorial-to-editing-skill/) | Ubah tutorial editing YouTube (Reels, faceless, Shorts) menjadi SKILL.md yang bisa dipakai ulang - ambil transkrip, ekstrak langkah & setting persis, normalisasi jadi resep F… |
| [`youtube-channel-ops-suite`](skills/penulisan-konten/youtube-channel-ops-suite/) | Loop operasional channel YouTube berbasis agent - skrip dengan 21 formula hook + skor, cut list dari transkrip, comment mining + draf balasan sesuai nada kreator, rencana min… |
| [`youtube-retention-scripting`](skills/penulisan-konten/youtube-retention-scripting/) | Blueprint riset niche RPM tinggi, packaging judul-thumbnail CTR, pattern-interrupt hook, dan skrip retensi 45-detik curiosity loop untuk YouTube & Shorts. |

<a id="lainnya"></a>
## Lainnya (5)

> Utilitas dan eksperimen lintas kategori

| Skill | Deskripsi |
|---|---|
| [`crypto-farming-ops`](skills/lainnya/crypto-farming-ops/) | Use when tracking or executing crypto farming tasks. |
| [`crypto-ops`](skills/lainnya/crypto-ops/) | Use for crypto tasks: testnet, whitelist, NFT mint, airdrop. |
| [`findmy`](skills/lainnya/findmy/) | Track Apple devices/AirTags via FindMy.app on macOS. |
| [`gif-search`](skills/lainnya/gif-search/) | Search/download GIFs from Tenor via curl + jq. |
| [`openhue`](skills/lainnya/openhue/) | Control Philips Hue lights, scenes, rooms via OpenHue CLI. |

[← Kembali ke halaman utama](README.md)
