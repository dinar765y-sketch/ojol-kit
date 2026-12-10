// HD painted textures (v2.2). Every Canvas2D texture is allocated TEX_SCALE x larger than its logical size and its 2D context is
// pre-scaled, so ALL existing draw code keeps using logical coordinates and simply comes out sharper (TEX_SCALE 2 = 4x the pixels).
// Why: at 1080x1920 a sign or screen that fills the frame is magnified; a 512 px texture shows stair-steps (checked on the grocery shop).
// Raise TEX_SCALE to 3 for extreme close-ups; it costs GPU memory (pixels grow with the square).
export const TEX_SCALE = 2;
export const hdCanvas = (w: number, h: number, s: number = TEX_SCALE): HTMLCanvasElement => {
  const c = document.createElement('canvas'); c.width = Math.round(w * s); c.height = Math.round(h * s);
  const raw = c.getContext.bind(c) as (t: string, o?: any) => any; let g: CanvasRenderingContext2D | null = null;
  (c as any).getContext = (t: string, o?: any) => { if (t !== '2d') return raw(t, o); if (!g) { g = raw('2d', o) as CanvasRenderingContext2D; g.scale(s, s); } return g; };
  return c;
};
