// Camera for "Ojol yang selalu telat": ~1.8-4 s per setup (the reference averaged 1.76 s: add more keys per shot for a snappier cut).
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {T} from '../../engine/core/clock';
import {SHOT_REAL as R} from './timeline';
/** the fuel gauge of the scooter parked in the workshop (scooter at 19, 4.9 facing -z: dial at 19, 0.97, 4.6) */
export const PROPS: Props = {gauge: [[19, 0.97, 4.6], 0.14]};
export const TAKES: Take[] = [
  {name: 'hook', why: 'the hero on his scooter, slow push', keys: [K(R.hook, 'rudi', 'MS', -25, 4, 40, {push: 1.06})]},
  {name: 'warung', why: 'angry customer vs tired boss at the warung', keys: [K(R.warung, ['pelanggan', 'koordinator'], 'MS', 10, 5, 42, {push: 1.05})]},
  {name: 'complain', why: 'close on the customer, then the boss', keys: [
    K(R.complain, 'pelanggan', 'MCU', -15, 3, 38, {push: 1.05}),
    K(T('complain', 'koordinator'), 'koordinator', 'MCU', 20, 3, 38, {move: 'arc', lead: 0.3, dur: 0.7, push: 1.04})]},
  {name: 'bengkel', why: 'workshop check-up', keys: [K(R.bengkel, ['montir', 'rudi'], 'MS', 0, 5, 42, {push: 1.04})]},
  {name: 'gauge', why: 'macro insert: the needle climbs to F', keys: [K(R.gauge, 'prop:gauge', 'CU', 0, 48, 34, {push: 1.08, ecu: true})]},
  {name: 'decide', why: 'boss decides to follow him', keys: [K(R.decide, 'koordinator', 'MCU', -60, 3, 38, {push: 1.06})]},
  {name: 'follow', why: 'tracking the scooter down the road', keys: [K(R.follow, 'rudi', 'FS', -60, 8, 48, {push: 1.02})]},
  {name: 'stop', why: 'helping the old man cross', keys: [K(R.stop, ['rudi', 'kakek'], 'FS', -35, 6, 44, {push: 1.03})]},
  {name: 'push', why: 'pushing the stalled scooter', keys: [K(R.push, ['rudi', 'ratna'], 'FS', 25, 5, 44, {push: 1.03})]},
  {name: 'arrive', why: 'late delivery, angry customer', keys: [K(R.arrive, ['rudi', 'pelanggan'], 'MS', 0, 5, 42, {push: 1.05})]},
  {name: 'twist', why: 'the old man is the customer\'s father', keys: [K(R.twist, ['kakek', 'pelanggan'], 'MS', -10, 5, 40, {push: 1.06})]},
  {name: 'end', why: 'wink to camera', keys: [K(R.end, 'rudi', 'MCU', 10, 3, 36, {push: 1.08})]},
];
export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
