import React from "react";
import { Composition } from "remotion";
import { FPS } from "./anim";
import { TOTAL_FRAMES } from "./shots";
import { TemanHalo } from "./TemanHalo";

// 9:16, 30 fps: satu fps untuk seluruh video (skill: aturan 1).
// Versi 16:9 tidak dibuat dengan crop; harus dikomposisi ulang (skill 03 §3.7).
export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="TemanHalo"
      component={TemanHalo}
      width={1080}
      height={1920}
      fps={FPS}
      durationInFrames={TOTAL_FRAMES}
    />
  );
};
