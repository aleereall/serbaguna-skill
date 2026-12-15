import React from "react";
import * as THREE from "three";
import type { V3 } from "./anim";
import { PAL } from "./palette";

/** Tebal outline dalam stud (skill 05 §5.4: 0.03-0.06). */
export const OUTLINE = 0.05;

type BlockProps = {
  size: V3;
  color: string;
  position?: V3;
  outline?: number;
  /** Tanpa pencahayaan (jendela menyala, lampu jalan). */
  unlit?: boolean;
};

/**
 * Balok gaya Roblox: material matte (metallic 0, roughness 0.65) dan outline
 * gaya "inverted hull" (kotak sedikit lebih besar, hanya sisi belakang yang digambar).
 */
export const Block: React.FC<BlockProps> = ({
  size,
  color,
  position = [0, 0, 0],
  outline = OUTLINE,
  unlit = false,
}) => (
  <group position={position}>
    <mesh castShadow={!unlit} receiveShadow={!unlit}>
      <boxGeometry args={size} />
      {unlit ? (
        <meshBasicMaterial color={color} />
      ) : (
        <meshStandardMaterial color={color} roughness={0.65} metalness={0} />
      )}
    </mesh>
    {outline > 0 ? (
      <mesh>
        <boxGeometry
          args={[
            size[0] + outline * 2,
            size[1] + outline * 2,
            size[2] + outline * 2,
          ]}
        />
        <meshBasicMaterial color={PAL.ink} side={THREE.BackSide} />
      </mesh>
    ) : null}
  </group>
);
