import React from "react";
import { SEAT_TOP, deg, type V3 } from "./anim";
import { Block } from "./Block";
import type { Face, Pose } from "./poses";

export type Colors = { skin: string; shirt: string; pants: string };

export const TEMAN_COLORS: Colors = {
  skin: "#F5CD30",
  shirt: "#E8894A",
  pants: "#4A6FA5",
};
export const PEMAIN_COLORS: Colors = {
  skin: "#E0AC69",
  shirt: "#F2F0EA",
  pants: "#7A5C3E",
};

const INK = "#1B1B1B";

const Ink: React.FC<{ size: V3; position: V3; rotZ?: number }> = ({
  size,
  position,
  rotZ = 0,
}) => (
  <mesh position={position} rotation={[0, 0, deg(rotZ)]}>
    <boxGeometry args={size} />
    <meshBasicMaterial color={INK} />
  </mesh>
);

/**
 * Wajah dari bidang tinta datar, seperti decal wajah Roblox. Ganti ekspresi =
 * ganti bentuk (skill 04 §4.5 cara 1), bukan shape key.
 */
const FaceArt: React.FC<{ face: Face; blink: boolean }> = ({ face, blink }) => {
  const eye: V3 = blink
    ? [0.2, 0.04, 0.02]
    : face === "surprised"
      ? [0.2, 0.34, 0.02]
      : [0.16, 0.26, 0.02];
  return (
    <>
      <Ink size={eye} position={[-0.27, 0.12, 0]} />
      <Ink size={eye} position={[0.27, 0.12, 0]} />

      {face === "sad" ? (
        <>
          <Ink size={[0.3, 0.05, 0.02]} position={[-0.27, 0.4, 0]} rotZ={24} />
          <Ink size={[0.3, 0.05, 0.02]} position={[0.27, 0.4, 0]} rotZ={-24} />
        </>
      ) : null}
      {face === "surprised" ? (
        <>
          <Ink size={[0.3, 0.05, 0.02]} position={[-0.27, 0.5, 0]} />
          <Ink size={[0.3, 0.05, 0.02]} position={[0.27, 0.5, 0]} />
        </>
      ) : null}

      {face === "neutral" ? (
        <Ink size={[0.32, 0.05, 0.02]} position={[0, -0.22, 0]} />
      ) : null}
      {face === "surprised" ? (
        <Ink size={[0.2, 0.26, 0.02]} position={[0, -0.24, 0]} />
      ) : null}
      {face === "happy" ? (
        <mesh position={[0, -0.02, 0]} rotation={[0, 0, Math.PI]}>
          <torusGeometry args={[0.24, 0.035, 6, 20, Math.PI]} />
          <meshBasicMaterial color={INK} />
        </mesh>
      ) : null}
      {face === "sad" ? (
        <mesh position={[0, -0.38, 0]}>
          <torusGeometry args={[0.2, 0.035, 6, 20, Math.PI]} />
          <meshBasicMaterial color={INK} />
        </mesh>
      ) : null}
    </>
  );
};

/**
 * Karakter blocky ~5 stud (kaki 1.9 + badan 1.9 + kepala 1.2), pivot di sendi:
 * pinggul, bahu, leher. Pose duduk memakai kaki lurus ke depan seperti R6.
 */
export const Character: React.FC<{ pose: Pose; colors: Colors }> = ({
  pose,
  colors,
}) => {
  if (!pose.visible) {
    return null;
  }
  // Saat duduk, pinggul tepat di permukaan duduk, jadi kaki (diputar -90°)
  // mendatar di setinggi bangku — seperti rig R6 yang duduk.
  const pivotY = pose.sit ? SEAT_TOP : 1.9;
  const upperY = pose.sit ? SEAT_TOP : 1.9;
  const legX = pose.sit ? -90 : 0;

  return (
    <group position={[pose.x, 0, pose.z]} rotation={[0, deg(pose.rotY), 0]}>
      {/* bayangan kontak: tanpa ini karakter terasa melayang (skill 05 §5.5) */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.03, 0]}>
        <circleGeometry args={[1.7, 28]} />
        <meshBasicMaterial
          color="#000000"
          transparent
          opacity={0.2}
          depthWrite={false}
        />
      </mesh>

      {/* kaki */}
      <group position={[0.5, pivotY, 0]} rotation={[deg(legX), 0, 0]}>
        <Block size={[0.95, 1.9, 0.95]} color={colors.pants} position={[0, -0.95, 0]} />
      </group>
      <group position={[-0.5, pivotY, 0]} rotation={[deg(legX), 0, 0]}>
        <Block size={[0.95, 1.9, 0.95]} color={colors.pants} position={[0, -0.95, 0]} />
      </group>

      {/* badan atas */}
      <group
        position={[0, upperY, 0]}
        rotation={[deg(pose.lean), 0, 0]}
        scale={[1, 1 + pose.breath, 1]}
      >
        <Block size={[2, 1.9, 1]} color={colors.shirt} position={[0, 0.95, 0]} />

        <group position={[1.45, 1.9, 0]} rotation={[0, 0, deg(pose.raiseR)]}>
          <Block size={[0.9, 1.9, 0.9]} color={colors.skin} position={[0, -0.95, 0]} />
        </group>
        <group position={[-1.45, 1.9, 0]} rotation={[0, 0, -deg(pose.raiseL)]}>
          <Block size={[0.9, 1.9, 0.9]} color={colors.skin} position={[0, -0.95, 0]} />
        </group>

        <group
          position={[0, 1.9, 0]}
          rotation={[deg(pose.headPitch), deg(pose.headYaw), 0]}
        >
          <Block size={[1.2, 1.2, 1.2]} color={colors.skin} position={[0, 0.6, 0]} />
          {/* 0.62: bidang wajah karakter 0.60, jadi decal tidak z-fight */}
          <group position={[0, 0.6, 0.62]}>
            <FaceArt face={pose.face} blink={pose.blink} />
          </group>
        </group>
      </group>
    </group>
  );
};
