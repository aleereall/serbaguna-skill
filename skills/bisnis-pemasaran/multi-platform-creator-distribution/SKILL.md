---
name: multi-platform-creator-distribution
description: "Sistem distribusi 1 topik pilar menjadi 1 video YouTube panjang + 12-14 klip pendek lintas YT Shorts, TikTok, IG Reels, dan FB Reels lewat API resmi atau Mixpost."
---

# Multi-Platform Creator Distribution (YT, TikTok, IG & FB)

Alur distribusi konten *create-once, distribute-natively* untuk mengubah **1 topik pilar** menjadi **1 video YouTube long-form + 10–14 klip pendek platform-native** yang terjadwal rapi di **YouTube Shorts, TikTok, Instagram Reels, dan Facebook Reels/Pages**.

> **Sumber tren X (Mei–Des 2026):**
> - [@shmidtqq](https://x.com/shmidtqq/status/2053522077559214245) — *Claude Content Factory + `publish.py` (YouTube Data API v3, Meta Graph API, TikTok Content Posting API v2 + GitHub Actions)* (676 likes, 1.9K bookmarks)
> - [@coolerwave](https://x.com/coolerwave/status/2129308800515461427) — *6-Role Social Content Factory + Self-Hosted `Mixpost` Scheduler* (795 likes, 1.7K bookmarks)
> - [@akvetnoy](https://x.com/akvetnoy/status/2111530571960557866) — *Meta Ads Manager MCP Workflow for FB & IG Creator/UGC Drafts* (401 likes)

## Kapan Menggunakan Skill Ini
- Menjaga konsistensi jadwal unggah harian lintas 4 platform (YT, TikTok, IG, FB) tanpa kerja manual berulang.
- Memisahkan metadata (judul, caption, hashtag, cover) per platform agar setiap unggahan terasa *native* dan tidak terdeteksi spam/watermark lintas platform.

## 6 Peran Modular Content Factory
1. **Scout**: Menentukan topik mingguan dari hasil `creator-outlier-research`.
2. **Writer**: Menulis 1 naskah pilar (YouTube long-form) + 4–6 variasi hook pendek (`youtube-retention-scripting` + `short-form-hook-scoring`).
3. **Designer**: Menyiapkan thumbnail 16:9 YouTube + cover 9:16 bersih (tanpa teks terpotong di grid IG/FB).
4. **Editor**: Memotong video panjang jadi klip 9:16 tanpa watermark lintas platform (`autoclip-shorts-factory` / `unattended-video-editing-room`).
5. **Publisher**: Menjadwalkan publikasi lewat API resmi / scheduler dengan *human-in-the-loop approval* sebelum tayang.
6. **Analyst**: Mengevaluasi CTR, 3-second hold, retention, save/share rate tiap minggu untuk mengkalibrasi batch berikutnya.

## Integrasi Publikasi & Penjadwalan Resmi

| Platform | Jalur Resmi / Scheduler | Catatan Metadata Native |
|---|---|---|
| **YouTube & Shorts** | YouTube Data API v3 / YouTube Studio | Judul ≤ 55 karakter, deskripsi + chapters (long-form), tag relevan, cover/thumbnail terpisah |
| **Instagram Reels** | Meta Graph API (`graph.facebook.com`) / Meta Business Suite / `Mixpost` | Caption bernilai simpan (*save*), 3–5 hashtag niche, cover rasio grid 4:5 aman |
| **Facebook Pages & Reels** | Meta Graph API / Meta Business Suite / `Mixpost` | Kalimat pembuka langsung memancing diskusi, subtitle kontras tinggi untuk penonton *mute* |
| **TikTok** | TikTok Content Posting API v2 / `Mixpost` / TikTok Studio | Upload file master bersih (tanpa watermark platform lain), 3–5 hashtag terarah + keyword SEO |

## Aturan Anti-Spam & Keamanan Akun
- **Jangan pernah upload ulang dengan watermark platform lain** (mis. logo TikTok di IG Reels / FB Reels / YT Shorts) — selalu render dari file master bersih.
- **Gunakan mode draft / review manusia** untuk kampanye berbayar (Meta Ads Manager MCP) dan publikasi terjadwal agar tidak terjadi salah jadwal/salah aset.
- Simpan seluruh API token/OAuth secret di environment variable / GitHub Secrets — dilarang keras menaruh kredensial di dalam repo.
