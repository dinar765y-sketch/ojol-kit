// "Ojol yang selalu telat" (fiction): who / what is where per frame (old frame = real frame, identity timeline).
// Zones (spbuData ZONES): warung kopi x -24 | road z 12..21 (lane z 14.6) | bengkel x 21.  Scooters live in st.cars (kind 'scooter').
import {TOTAL, shotAt, ease, type V3} from '../../engine/core/clock';
import {autoGaze, carOn, type Key} from '../../engine/core/staging';
import {PersonP, seq} from '../../engine/chars/rig';
import type {CarP, MeterP, Things} from '../../engine/kits/downtown/street';
import type {CartP} from '../../engine/kits/grocery/store';
import {SCOOTER, seatOnScooter} from '../../engine/kits/spbu/spbuData';
export {TOTAL, shotAt};
export type Stage = {people: PersonP[]; carts: CartP[]; extra: string[]; cars: CarP[]; meters: MeterP[]; things: Things; clock: number; nStoryCars: number};

const CYAN = '#2bb5c9', ORANGE = '#e8662a', RUST = '#b8402a', PINK = '#e0507a';
/** a scooter standing still */
const park = (p: V3, ry: number, col: string, box?: string, fuel = 0.7): CarP => ({p, ry, col, box, fuel, kind: 'scooter', hl: SCOOTER.hl, hw: SCOOTER.hw});
/** a scooter on a path (frames, x, z keys): yaw follows the path, wheels turn with the distance */
const ride = (keys: Key[], lf: number, col: string, box?: string, fuel = 0.7): CarP => ({...carOn(keys, lf, col, 0), box, fuel, kind: 'scooter', hl: SCOOTER.hl, hw: SCOOTER.hw});
/** the rider of a scooter pose */
const rider = (who: PersonP['who'], c: CarP, o: Partial<PersonP> = {}): PersonP => ({who, p: seatOnScooter(c), sit: true, inCar: true, view: 'side', dir: Math.cos(c.ry ?? 0) >= 0 ? 1 : -1, act: 'idle', ...o});

export function stage(f: number): Stage {
  const s = shotAt(f), lf = s.lf, P: PersonP[] = [], K: CarP[] = [], Mt: MeterP[] = [];
  switch (s.name) {
    case 'hook': { const c = park([-3, 0, 14.6], Math.PI, CYAN, ORANGE); K.push(c); P.push(rider('rudi', c, {expr: 'happy', gaze: 'cam'})); break; }
    case 'warung':
      P.push({who: 'pelanggan', p: [-22.6, 0, 3.5], ...seq(lf, [[0, 'talk', 'angry'], [60, 'point', 'angry']]), talk: true}, {who: 'koordinator', p: [-25.4, 0, 3.5], act: 'slump', expr: 'tired'}, {who: 'ratna', p: [-24, 0, 2.4], act: 'idle', expr: 'worried'}); break;
    case 'complain':
      P.push({who: 'pelanggan', p: [-22.6, 0, 3.5], act: 'point', expr: 'angry', talk: true}, {who: 'koordinator', p: [-25.4, 0, 3.5], act: 'tired', expr: 'tired'}, {who: 'ratna', p: [-24, 0, 2.4], ...seq(lf, [[0, 'idle', 'worried'], [50, 'shrug', 'worried']])}); break;
    case 'bengkel': case 'gauge': {
      K.push(park([19, 0, 4.9], Math.PI / 2, CYAN, ORANGE, s.name === 'gauge' ? 0.45 + 0.5 * ease(lf / 45) : 0.9));
      P.push({who: 'montir', p: [21, 0, 2.2], act: 'talk', expr: 'neutral', talk: true}, {who: 'rudi', p: [22.8, 0, 4.2], ...seq(lf, [[0, 'idle', 'happy'], [60, 'wave', 'happy']])}); break; }
    case 'decide':
      P.push({who: 'koordinator', p: [-24.6, 0, 3.5], ...seq(lf, [[0, 'idle', 'tired'], [30, 'point', 'proud']]), gaze: 'cam'}, {who: 'ratna', p: [-23.2, 0, 3.2], act: 'idle', expr: 'surprised'}); break;
    case 'follow': {
      const a = ride([[0, -14, 14.6], [96, 4, 14.6]], lf, CYAN, ORANGE), b = ride([[0, -19, 14.6], [96, -1, 14.6]], lf, RUST);
      K.push(a, b); P.push(rider('rudi', a, {expr: 'happy'}), rider('koordinator', b, {expr: 'worried'})); break; }
    case 'stop': {
      const z = 12.6 + 7 * ease(lf / 125), a = park([8, 0, 13.4], 0, CYAN, ORANGE), b = park([-2, 0, 13.2], 0, RUST);
      K.push(a, b); P.push({who: 'kakek', p: [5.3, 0, z], act: 'tiredWalk', expr: 'worried'}, {who: 'rudi', p: [5.95, 0, z], act: 'walk', expr: 'happy'}, rider('koordinator', b, {expr: 'surprised'})); break; }
    case 'push': {
      const keys: Key[] = [[0, -3, 15.5], [120, 3, 15.5]], c = ride(keys, lf, ORANGE, undefined, 0.05), x = c.p[0];
      K.push(c); P.push({who: 'rudi', p: [x - 0.95, 0, 15.3], act: 'push', expr: 'happy', dir: 1}, {who: 'ratna', p: [x - 1.45, 0, 15.9], act: 'push', expr: 'tired', dir: 1}); break; }
    case 'arrive': {
      K.push(park([0.8, 0, 14.4], Math.PI, CYAN, ORANGE));
      P.push({who: 'pelanggan', p: [-2.2, 0, 12.9], act: 'point', expr: 'angry', talk: true}, {who: 'rudi', p: [-0.3, 0, 13.0], act: 'idle', expr: 'worried'}); break; }
    case 'twist': {
      K.push(park([0.8, 0, 14.4], Math.PI, CYAN, ORANGE));
      P.push({who: 'pelanggan', p: [-2.2, 0, 12.9], ...seq(lf, [[0, 'idle', 'surprised'], [45, 'shrug', 'happy']])}, {who: 'rudi', p: [-0.3, 0, 13.0], act: 'idle', expr: 'surprised'},
        {who: 'kakek', p: [4 - 2.8 * ease(lf / 40), 0, 12.9], act: lf < 40 ? 'tiredWalk' : 'present', expr: 'happy'}); break; }
    case 'end': { const c = park([0, 0, 14.6], Math.PI, CYAN, ORANGE); K.push(c); P.push(rider('rudi', c, {...seq(lf, [[0, 'idle', 'happy'], [70, 'wink', 'smug']]), gaze: 'cam'})); break; }
  }
  autoGaze(P, Mt);
  return {people: P, carts: [], extra: [], cars: K, meters: Mt, things: {}, clock: 9 + f / 30 / 120, nStoryCars: K.length};
}
