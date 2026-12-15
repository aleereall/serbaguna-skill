import React from "react";
import { BENCH_X, SEAT_TOP, type V3 } from "./anim";
import { Block } from "./Block";
import { PAL } from "./palette";

type Building = { x: number; w: number; h: number; color: string };

// Latar jauh: sederhana, tanpa detail yang menarik mata (skill 02 §2.3).
const BUILDINGS: Building[] = [
  { x: -11, w: 8, h: 14, color: PAL.biru },
  { x: -3, w: 7, h: 9, color: PAL.krem },
  { x: 4, w: 7, h: 12, color: PAL.jingga },
  { x: 12, w: 8, h: 8, color: "#3D4C6B" },
];
const BUILDING_Z = -16;
const BUILDING_D = 8;

const Windows: React.FC<{ b: Building; index: number }> = ({ b, index }) => {
  const cols = Math.max(1, Math.floor(b.w / 2.4));
  const left = b.x - ((cols - 1) * 2.4) / 2;
  const front = BUILDING_Z + BUILDING_D / 2 + 0.06;
  const wins: React.ReactNode[] = [];
  for (let c = 0; c < cols; c++) {
    for (let y = 3.2; y < b.h - 1.2; y += 2.8) {
      const lit = (index * 7 + c * 3 + Math.round(y)) % 4 !== 0;
      const pos: V3 = [left + c * 2.4, y, front];
      wins.push(
        <Block
          key={`${c}-${y}`}
          size={[1.2, 1.4, 0.1]}
          color={lit ? "#FFD27A" : "#1F2840"}
          position={pos}
          outline={0}
          unlit
        />,
      );
    }
  }
  return <>{wins}</>;
};

const Bench: React.FC = () => (
  <group position={[BENCH_X, 0, 0]}>
    <Block size={[6.8, 0.3, 1.6]} color={PAL.biru} position={[0, SEAT_TOP - 0.15, 0]} />
    <Block size={[6.8, 1.5, 0.25]} color={PAL.biru} position={[0, SEAT_TOP + 0.75, -0.7]} />
    <Block size={[0.4, SEAT_TOP - 0.3, 1.2]} color="#1B2233" position={[-3, (SEAT_TOP - 0.3) / 2, 0]} />
    <Block size={[0.4, SEAT_TOP - 0.3, 1.2]} color="#1B2233" position={[3, (SEAT_TOP - 0.3) / 2, 0]} />
  </group>
);

const LampPost: React.FC = () => (
  <group position={[-3.4, 0, -2.5]}>
    <Block size={[0.3, 8, 0.3]} color="#1B2233" position={[0, 4, 0]} />
    <Block size={[1.3, 0.5, 0.9]} color="#FFE9A8" position={[0, 8.2, 0]} outline={0.04} unlit />
  </group>
);

/** Set satu jalan desa: jalan, empat bangunan, tiang lampu, bangku. */
export const World: React.FC = () => (
  <>
    {/* tanah (biru kelabu, kontras dengan kulit kuning dan baju jingga) */}
    <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
      <planeGeometry args={[400, 400]} />
      <meshStandardMaterial color="#5B6B8C" roughness={0.9} metalness={0} />
    </mesh>
    {/* jalan setapak */}
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.01, 2.5]} receiveShadow>
      <planeGeometry args={[400, 9]} />
      <meshStandardMaterial color="#E6D5B5" roughness={0.9} metalness={0} />
    </mesh>

    {BUILDINGS.map((b, i) => (
      <React.Fragment key={b.x}>
        <Block
          size={[b.w, b.h, BUILDING_D]}
          color={b.color}
          position={[b.x, b.h / 2, BUILDING_Z]}
          outline={0.08}
        />
        <Windows b={b} index={i} />
      </React.Fragment>
    ))}

    <LampPost />
    <Bench />
  </>
);
