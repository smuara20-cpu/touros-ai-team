"use client";

import { useAnimations, useFBX } from "@react-three/drei";
import { useEffect, useMemo, useRef } from "react";
import * as THREE from "three";
import { clone as cloneSkeleton } from "three/addons/utils/SkeletonUtils.js";

export type QuaterniusCharacterVariant =
  | "male-casual"
  | "male-long-sleeve"
  | "male-shirt"
  | "male-suit"
  | "female-casual"
  | "female-alternative"
  | "female-dress"
  | "female-tank-top";

const CHARACTER_ASSETS: Record<QuaterniusCharacterVariant, string> = {
  "male-casual": "/assets/touros-office/characters/Smooth_Male_Casual.fbx",
  "male-long-sleeve": "/assets/touros-office/characters/Smooth_Male_LongSleeve.fbx",
  "male-shirt": "/assets/touros-office/characters/Smooth_Male_Shirt.fbx",
  "male-suit": "/assets/touros-office/characters/Smooth_Male_Suit.fbx",
  "female-casual": "/assets/touros-office/characters/Smooth_Female_Casual.fbx",
  "female-alternative": "/assets/touros-office/characters/Smooth_Female_Alternative.fbx",
  "female-dress": "/assets/touros-office/characters/Smooth_Female_Dress.fbx",
  "female-tank-top": "/assets/touros-office/characters/Smooth_Female_TankTop.fbx",
};

export function QuaterniusCharacter({
  variant,
  height = 1.72,
  tint,
  playAnimations = true,
}: {
  variant: QuaterniusCharacterVariant;
  height?: number;
  tint?: string;
  playAnimations?: boolean;
}) {
  const source = useFBX(CHARACTER_ASSETS[variant]);
  const root = useRef<THREE.Group>(null);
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
          if ("color" in next) (next as THREE.MeshStandardMaterial).color.lerp(new THREE.Color(tint), 0.12);
          return next;
        });
      }
    });
    const bounds = new THREE.Box3().setFromObject(clone);
    const size = new THREE.Vector3();
    const center = new THREE.Vector3();
    bounds.getSize(size);
    bounds.getCenter(center);
    const safeHeight = Math.max(size.y, 0.001);
    clone.scale.multiplyScalar(height / safeHeight);
    clone.position.set(-center.x * (height / safeHeight), -bounds.min.y * (height / safeHeight), -center.z * (height / safeHeight));
    return clone;
  }, [source, height, tint]);

  const animations = useAnimations(source.animations, root);

  useEffect(() => {
    if (!playAnimations) {
      animations.actions && Object.values(animations.actions).forEach((action) => action?.stop());
      return;
    }
    const firstAction = Object.values(animations.actions).find(Boolean);
    firstAction?.reset().fadeIn(0.2).play();
    return () => { firstAction?.fadeOut(0.15); };
  }, [animations.actions, playAnimations]);

  return <group ref={root}><primitive object={model} /></group>;
}

export function getQuaterniusCharacterVariant(agentName: string): QuaterniusCharacterVariant {
  const name = agentName.trim().toLowerCase();
  const female = new Set(["sophia", "ereuna", "eikona", "nami", "bayan", "tibyan"]);
  if (female.has(name)) {
    const variants: Record<string, QuaterniusCharacterVariant> = {
      sophia: "female-dress",
      ereuna: "female-alternative",
      eikona: "female-casual",
      nami: "female-tank-top",
      bayan: "female-dress",
      tibyan: "female-alternative",
    };
    return variants[name];
  }
  const variants: Record<string, QuaterniusCharacterVariant> = {
    logos: "male-suit",
    nibras: "male-long-sleeve",
    zayyan: "male-casual",
    siraj: "male-shirt",
    rifq: "male-casual",
    mizan: "male-suit",
    proodos: "male-shirt",
    genosis: "male-long-sleeve",
  };
  return variants[name] ?? "male-casual";
}
