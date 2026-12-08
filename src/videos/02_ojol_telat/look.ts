// "Ojol yang selalu telat": daylight kampung street, no interiors. LAMPS / SHAFTS are read by Video.tsx (glow sprites, light shafts).
import type {Tod} from '../../engine/look/look';
import {LAMPS as KIT_LAMPS} from '../../engine/kits/spbu/spbuData';
export const TOD: [number, Tod][] = [[0, 'day']];
export const INTERIOR = {shots: [] as string[], centre: [0, 0] as [number, number], pool: [0, 0, 0] as [number, number, number],
  lamp: [0, 2.3, 0] as [number, number, number], lampPt: [0, 2.25, 0] as [number, number, number], cool: [0, 2.2, 0] as [number, number, number], warm: [0, 2.7, 0] as [number, number, number]};
export const MOOD = (_f: number) => 0;
export const LAMPS = KIT_LAMPS.slice(3);          // only the warung bulbs (the first three belong to the petrol pumps)
export const SHAFTS: [number, number][] = [[-22, 3], [20, 4]];
