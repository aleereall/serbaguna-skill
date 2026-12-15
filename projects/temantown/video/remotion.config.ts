import { Config } from "@remotion/cli/config";

// Renderer GL TIDAK diset di sini: runner GitHub Actions tidak punya GPU, dan
// `angle` gagal di sana (Remotion 4). Script npm memberi --gl sendiri:
//   npm run render       -> --gl=swangle  (software, jalan di mana saja)
//   npm run render:gpu   -> --gl=angle    (kalau mesinmu punya GPU)
Config.setVideoImageFormat("jpeg");
Config.setOverwriteOutput(true);
