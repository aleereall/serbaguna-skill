import { ThreeCanvas } from "@remotion/three";
import React from "react";
import {
  AbsoluteFill,
  interpolate,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { CameraRig } from "./CameraRig";
import { Character, PEMAIN_COLORS, TEMAN_COLORS } from "./Character";
import { PAL } from "./palette";
import { pemainPose, temanPose } from "./poses";
import { TOTAL_FRAMES } from "./shots";
import { World } from "./World";

/**
 * Cahaya: key hangat dari kiri-depan, fill biru dingin dari kanan, ambient.
 * Intensitas fisik three r155+ (tanpa pengali pi): ambient 1.3 + key 2.4 kira-kira
 * menghasilkan nilai 0.9-1.0 pada permukaan yang menghadap key.
 */
const Lights: React.FC = () => (
  <>
    <ambientLight intensity={1.3} color="#FFF2E0" />
    <directionalLight
      position={[-12, 20, 18]}
      intensity={2.4}
      color="#FFE2B8"
      castShadow
      shadow-mapSize={[2048, 2048]}
      shadow-camera-left={-26}
      shadow-camera-right={26}
      shadow-camera-top={26}
      shadow-camera-bottom={-26}
      shadow-camera-near={1}
      shadow-camera-far={80}
      shadow-bias={-0.0005}
      shadow-normalBias={0.05}
    />
    <directionalLight position={[14, 8, 10]} intensity={0.7} color="#9DB4FF" />
  </>
);

/** Judul penutup di dalam safe area 9:16 (skill 07 §7.6: 220 px atas, 420 px bawah). */
const Outro: React.FC = () => {
  const frame = useCurrentFrame();
  const opacity = interpolate(frame, [276, 290], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const lift = interpolate(frame, [276, 290], [16, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <AbsoluteFill
      style={{
        alignItems: "center",
        justifyContent: "flex-start",
        paddingTop: 300,
        opacity,
        transform: `translateY(${lift}px)`,
      }}
    >
      <div
        style={{
          fontFamily: "Helvetica, Arial, sans-serif",
          fontWeight: 900,
          fontSize: 150,
          letterSpacing: 2,
          color: PAL.krem,
          WebkitTextStroke: `10px ${PAL.ink}`,
          paintOrder: "stroke fill",
        }}
      >
        TemanTown
      </div>
    </AbsoluteFill>
  );
};

export const TemanHalo: React.FC = () => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const teman = temanPose(Math.min(frame, TOTAL_FRAMES - 1));
  const pemain = pemainPose(Math.min(frame, TOTAL_FRAMES - 1));

  return (
    <AbsoluteFill style={{ backgroundColor: PAL.sky }}>
      <ThreeCanvas flat shadows width={width} height={height}>
        <color attach="background" args={[PAL.sky]} />
        <CameraRig />
        <Lights />
        <World />
        <Character pose={teman} colors={TEMAN_COLORS} />
        <Character pose={pemain} colors={PEMAIN_COLORS} />
      </ThreeCanvas>
      <Outro />
    </AbsoluteFill>
  );
};
