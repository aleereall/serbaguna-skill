import { useThree } from "@react-three/fiber";
import React, { useLayoutEffect } from "react";
import * as THREE from "three";
import { useCurrentFrame, useVideoConfig } from "remotion";
import { deg, lensToVFov } from "./anim";
import { shotAt } from "./shots";

/**
 * Kamera per shot, dihitung dari frame (tanpa useFrame, supaya bisa di-scrub).
 * useLayoutEffect, bukan useEffect: <ThreeCanvas> memanggil advance() di
 * useEffect, dan layout effect selalu selesai lebih dulu, jadi kamera sudah
 * di posisi baru saat frame digambar.
 */
export const CameraRig: React.FC = () => {
  const camera = useThree((s) => s.camera) as THREE.PerspectiveCamera;
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();

  useLayoutEffect(() => {
    const shot = shotAt(frame);
    const pose = shot.cam(frame - shot.from);

    camera.fov = lensToVFov(shot.lens);
    camera.aspect = width / height;
    camera.near = 0.05; // clip start kecil agar close-up wajah tidak terpotong
    camera.far = 1000;
    camera.position.set(...pose.pos);
    camera.up.set(0, 1, 0);
    camera.lookAt(...pose.look);
    if (pose.roll) {
      camera.rotateZ(deg(pose.roll));
    }
    camera.updateProjectionMatrix();
  }, [camera, frame, width, height]);

  return null;
};
