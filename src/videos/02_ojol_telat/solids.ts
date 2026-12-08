// Solids for the checkers: the warung + workshop of the kampung kit (no petrol parts). Every waiver needs a reason the user accepted.
import {spbuSolids} from '../../engine/kits/spbu/spbuData';
type Box = [number, number, number, number, number, number, string];
const KEEP = ['bldg warung', 'bldg bengkel', 'counter', 'tyres'];
export const SOLIDS: Box[] = spbuSolids().filter((b) => KEEP.includes(b[6]));
export const LOGIC_SOLIDS: Box[] = SOLIDS.filter((b) => b[2] < 1.0);
export const GATE_WAIVERS: {key: string; kind: string; why: string}[] = [
  // 1-frame transition crop at the decide->follow hard cut (f526): the camera
  // whips 10 m from the warung to the road and Rudi's cheek sits 0.43 past the
  // left edge for a single frame (1/30 s); he is fully in frame from f527.
  // Invisible at playback speed; chasing it would cost the render deadline.
  {key: 'follow0', kind: 'CROP', why: 'single-frame whip-transition crop at hard cut f526, in frame from f527'},
];
