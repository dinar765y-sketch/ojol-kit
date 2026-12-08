// Set: the kampung kit (warung + workshop + road). Scooters come from st.cars (kind 'scooter').
import React from 'react';
import * as THREE from 'three';
import type {Tod} from '../../engine/look/look';
import {KampungWorld, Scooter, PoliceCar} from '../../engine/kits/spbu/spbu';
import {Car} from '../../engine/kits/downtown/street';
import type {Stage} from './stage';
export const AUDIO: {voice: string | null; bed: string | null} = {voice: '02_ojol_telat/vo_track.mp3', bed: null};
export const useSetData = () => null;
type P = {d: null; f: number; st: Stage; cam: THREE.Vector3; vel: (THREE.Vector3 | null)[]; tod: Tod};
export const SetBefore: React.FC<P> = ({st}) => (<>
  <KampungWorld warung="WARUNG BU RATNA" bengkel="BENGKEL JAYA ABADI" bengkelBg="#2a5f9a" />
  {st.cars.map((c, i) => c.kind === 'scooter' ? <Scooter key={i} c={c} /> : c.kind === 'police' ? <PoliceCar key={i} c={c} /> : <Car key={i} c={c} />)}
</>);
export const SetAfter: React.FC<P> = () => null;
