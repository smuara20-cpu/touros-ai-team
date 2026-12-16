"use client";

import { useFBX } from "@react-three/drei";
import { useMemo } from "react";
import * as THREE from "three";
import { clone as cloneSkeleton } from "three/addons/utils/SkeletonUtils.js";

export type QuaterniusFurnitureAsset =
  | "Desk" | "OfficeChair" | "Chair" | "Table" | "Table2"
  | "Sofa" | "Sofa2" | "Sofa3" | "Sofa_individual"
  | "BedTwin" | "BedDouble" | "Bookcase" | "Bookcase_Books"
  | "Closet" | "ShortCloset" | "Stool" | "NightStand"
  | "Door1" | "Door2" | "Door3";

export function QuaterniusFurniture({
  asset,
  scale = 1,
  tint,
}: {
  asset: QuaterniusFurnitureAsset;
  scale?: number;
  tint?: string;
}) {
  const source = useFBX(`/assets/touros-office/furniture/${asset}.fbx`);
  const model = useMemo(() => {
    const clone = cloneSkeleton(source);
    clone.traverse((node) => {
      if (!(node instanceof THREE.Mesh)) return;
      node.castShadow = true;
      node.receiveShadow = true;
      if (tint) {
        const materials = Array.isArray(node.material) ? node.material : [node.material];
        node.material = materials.map((material) => {
          const next = material.clone();
          if ("color" in next) (next as THREE.MeshStandardMaterial).color.lerp(new THREE.Color(tint), 0.18);
          return next;
        });
      }
    });
    return clone;
  }, [source, tint]);
  return <primitive object={model} scale={scale} />;
}
