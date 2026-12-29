// Reusable 3D toon characters for Mumbai Group Chat. toon({skin,hair,shirt,pants,style,...}) -> {g, face(), arm(), head}
import * as THREE from 'three';
const M = (color, rough = .45, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: rough, ...o });
export const mesh = (geo, mat, p = [0, 0, 0], s = [1, 1, 1], r = [0, 0, 0]) => { const m = new THREE.Mesh(geo, mat); m.position.set(...p); m.scale.set(...s); m.rotation.set(...r); m.castShadow = m.receiveShadow = true; return m; };
const S = new THREE.SphereGeometry(1, 24, 16), Cap = (r, l) => new THREE.CapsuleGeometry(r, l, 5, 12);
export const mat = M;
const FACE = new THREE.SphereGeometry(1, 56, 44); { const p = FACE.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i), k = y < 0 ? 1 - .2 * Math.pow(-y, 1.7) + .05 * Math.sin(Math.min(1, -y * 2) * Math.PI) : 1; p.setX(i, p.getX(i) * k); p.setZ(i, p.getZ(i) * (y < 0 ? 1 - .12 * y * y : 1)); } FACE.computeVertexNormals(); }
const LID = new THREE.SphereGeometry(1, 32, 16, 0, 6.2832, 0, 1.5);
export function toon(o = {}) {
  const c = { skin: 0xc98a5e, hair: 0x1b1012, shirt: 0xff3d8b, pants: 0x232a63, shoe: 0xffffff, style: 'quiff', ...o };
  const g = new THREE.Group(), body = new THREE.Group(), head = new THREE.Group(); g.add(body); body.add(head); head.position.y = 1.72; head.scale.setScalar(.96);
  const skin = M(c.skin, .5), hair = M(c.hair, .25), shirt = M(c.shirt, .6), dark = M(0x16122b, .2), white = M(0xffffff, .15);
  head.add(mesh(FACE, skin, [0, 0, 0], [.6, .6, .55]), mesh(S, skin, [-.59, -.05, 0], [.09, .13, .07]), mesh(S, skin, [.59, -.05, 0], [.09, .13, .07]), mesh(S, skin, [0, -.13, .54], [.05, .042, .05]));
  for (const x of [-.36, .36]) head.add(mesh(S, M(0xff6f7d, .7, { transparent: true, opacity: .38 }), [x * .98, -.21, .42], [.095, .055, .045]));
  const eyes = [-.225, .225].map(x => {
    const e = new THREE.Group(); e.position.set(x, .06, .47); head.add(e);
    const iris = new THREE.Group(), gl = new THREE.MeshBasicMaterial({ color: 0xffffff }); iris.add(mesh(S, M(c.eye || 0x5a2c10, .1), [0, 0, 0], [.118, .138, .03]), mesh(S, M(0xb8662a, .15), [0, -.045, .012], [.082, .07, .024]), mesh(S, dark, [0, .008, .02], [.068, .082, .024]), mesh(S, gl, [.042, .058, .045], [.034, .04, .012]), mesh(S, gl, [-.04, -.055, .043], [.015, .018, .01]));
    const ball = mesh(S, white, [0, 0, 0], [.172, .205, .1]); const lid = mesh(LID, skin, [0, 0, .004], [.182, .216, .125]);
    const arc = mesh(new THREE.TorusGeometry(.125, .024, 12, 28, Math.PI), dark, [0, -.05, .1]); const brow = mesh(Cap(.026, .19), hair, [0, .27, .1], [1, 1, .8], [0, 0, Math.PI / 2]);
    const lash = new THREE.Group(); lash.add(mesh(new THREE.TorusGeometry(.178, .017, 10, 30, 2.3), dark, [0, .012, .055], [1, 1.17, 1], [0, 0, .42])); if (c.lashes) for (const q of [0, 1, 2]) lash.add(mesh(new THREE.ConeGeometry(.014, .08, 8), dark, [Math.sign(x) * (.15 + q * .012), .13 - q * .055, .06], [1, 1, 1], [0, 0, -Math.sign(x) * (.8 + q * .3)]));
    e.add(lash);
    e.add(ball, iris, lid, arc, brow); return { ball, iris, lid, arc, brow, lash, x };
  });
  const mo = new THREE.Group(); mo.position.set(0, -.31, .45); mo.rotation.x = .22; head.add(mo);
  const hole = mesh(S, M(0x4a0b18, .4), [0, 0, 0], [.17, .1, .07]), tongue = mesh(S, M(0xff6b7d, .4), [0, -.05, .035], [.1, .05, .05]), teeth = mesh(S, white, [0, .06, .035], [.12, .03, .045]); mo.add(hole, tongue, teeth);
  // hair
  const H = new THREE.Group(); head.add(H); hair.color.set(c.hair); const E = (p, z, r = [0, 0, 0]) => H.add(mesh(S, hair, p, z, r));
  H.add(mesh(new THREE.SphereGeometry(1, 48, 28, 0, 6.2832, 0, 1.5), hair, [0, .05, -.06], [.622, .64, .585], [-.52, 0, 0]));
  if (c.style === 'quiff') { E([-.02, .6, .22], [.44, .2, .26], [.1, 0, -.12]); E([.2, .7, .26], [.3, .17, .22], [0, 0, -.35]); E([-.26, .56, .28], [.24, .15, .18], [0, 0, .35]); E([.36, .6, .16], [.2, .16, .2], [0, 0, -.7]); }
  if (c.style === 'spiky') for (const [x, y, z, a, l] of [[-.42, .5, .2, .75, .8], [-.24, .62, .3, .35, 1], [-.03, .68, .33, .02, 1.12], [.19, .65, .3, -.32, 1.05], [.4, .53, .2, -.72, .85], [-.3, .66, .02, .5, 1], [.02, .75, .04, 0, 1.1], [.3, .67, .02, -.5, 1]]) E([x, y, z], [.13, .25 * l, .14], [.5 - z * .4, 0, a]);
  if (c.style === 'tails') { for (const q of [-1, 1]) { E([q * .3, .42, .33], [.31, .17, .16], [.35, 0, -q * .62]); H.add(mesh(new THREE.TorusGeometry(.085, .04, 10, 24), M(0xffd600), [q * .6, .3, -.08], [1, 1, 1], [0, Math.PI / 2, 0])); E([q * .76, .2, -.08], [.17, .2, .17]); E([q * .84, -.06, -.06], [.15, .24, .15], [0, 0, q * .18]); E([q * .84, -.3, -.04], [.09, .15, .09], [0, 0, -q * .2]); } }
  if (c.style === 'side') { E([.12, .56, .26], [.47, .17, .25], [.15, 0, -.2]); E([-.34, .5, .27], [.2, .12, .17], [0, 0, .75]); E([.4, .43, .2], [.16, .22, .2], [0, 0, .35]); }
  for (const q of [-1, 1]) E([q * .565, .06, .02], [.06, .17, .13]);
  const tache = new THREE.Group(); for (const x of [-1, 1]) tache.add(mesh(Cap(.05, .16), hair, [x * .11, -.17, .54], [1, 1, .8], [0, 0, x * 1.25])); tache.visible = !!c.tache; head.add(tache);
  if (c.glasses) { const gm = M(c.glasses, .2, { metalness: .7 }); for (const x of [-.225, .225]) head.add(mesh(new THREE.TorusGeometry(.215, .02, 10, 40), gm, [x, .05, .6])); head.add(mesh(Cap(.016, .05), gm, [0, .07, .62], [1, 1, 1], [0, 0, Math.PI / 2])); }
  const shades = new THREE.Group(); if (c.shades) { for (const x of [-.24, .24]) shades.add(mesh(S, M(0x0a0a12, .05), [x, 0, 0], [.225, .17, .05])); shades.add(mesh(Cap(.025, .12), dark, [0, .06, 0], [1, 1, 1], [0, 0, Math.PI / 2])); shades.position.set(0, .06, .62); head.add(shades); }
  // body
  const trim = M(c.trim || 0xffffff, .6);
  body.add(mesh(Cap(.09, .1), skin, [0, 1.12, 0]), mesh(new THREE.CylinderGeometry(.2, .27, .52, 32), shirt, [0, .8, 0], [1.08, 1, .85]), mesh(S, shirt, [0, 1.05, 0], [.235, .1, .185]), mesh(S, shirt, [0, .55, 0], [.292, .07, .23]));
  if (!c.suit) { body.add(mesh(new THREE.TorusGeometry(.15, .05, 12, 32), shirt, [0, 1.12, -.01], [1.1, .95, 1], [1.35, 0, 0]), mesh(new THREE.CylinderGeometry(.262, .272, .05, 32), trim, [0, .59, 0], [1.09, 1, .87])); for (const q of [-.06, .06]) body.add(mesh(Cap(.01, .13), trim, [q, .97, .2], [1, 1, 1], [.2, 0, 0])); body.add(mesh(Cap(.055, .13), M(new THREE.Color(c.shirt).multiplyScalar(.8), .7), [0, .7, .2], [1, 1, .5], [0, 0, Math.PI / 2])); }
  if (c.suit) { body.add(mesh(new THREE.ConeGeometry(.12, .34, 3), white, [0, .96, .165], [1, 1, .4], [Math.PI - .12, 0, 0]), mesh(new THREE.ConeGeometry(.045, .4, 4), M(0x8b2be2), [0, .9, .215], [1, 1, .5])); }
  if (c.chain) body.add(mesh(new THREE.TorusGeometry(.15, .022, 10, 40), M(0xffc21a, .2, { metalness: .8 }), [0, .99, .1], [1, 1.2, 1], [-.75, 0, 0]));
  for (const x of [-.14, .14]) body.add(mesh(Cap(.092, .3), M(c.pants, .7), [x * .9, .32, 0]), mesh(S, M(c.shoe, .3), [x * .95, .07, .06], [.115, .085, .19]));
  const arms = [-1, 1].map(s => { const a = new THREE.Group(), f = new THREE.Group(); a.position.set(s * .235, 1.04, 0); a.add(mesh(Cap(.066, .22), shirt, [0, -.13, 0])); f.position.y = -.28; f.add(mesh(Cap(.06, .18), shirt, [0, -.09, 0]), mesh(S, skin, [0, -.27, 0], [.095, .1, .09]), mesh(S, skin, [-s * .07, -.24, .04], [.035, .05, .035])); a.add(f); body.add(a); return { a, f, s }; });
  g.traverse(m => { if (m.isMesh) m.castShadow = true; });
  return { g, body, head, hair, tache, shades, arms,
    // out: arm lift sideways, fwd: lift forward, bend: elbow
    arm(i, out, fwd = 0, bend = 0) { const r = arms[i]; r.a.rotation.set(-fwd, 0, r.s * out); r.f.rotation.set(-bend, 0, 0); },
    face({ m = 0, wide = 1, lid = 0, look = [0, 0], brow = 0, sad = 0, happy = false, t = 0, smile = 0 }) {
      const bl = (t * .37 + (c.shirt % 7) * .1) % 1 < .035 ? 1 : 0, L = Math.max(lid, bl);
      eyes.forEach((e, i) => { const s = i ? 1 : -1; e.ball.visible = e.iris.visible = e.lash.visible = !happy; e.lid.visible = !happy && L > .02; e.arc.visible = happy; e.ball.scale.set(.172 * wide, .205 * wide, .1); e.iris.position.set(look[0] * .06, look[1] * .06, .085); e.lid.rotation.x = -1.15 + 2.45 * L; e.lash.position.y = -.2 * L; e.brow.position.y = .27 + brow * .08 + (wide - 1) * .2; e.brow.rotation.z = Math.PI / 2 + s * (-sad * .45); });
      hole.scale.set(.13 + .05 * smile + .03 * m, .02 + .15 * m + .04 * smile, .07); tongue.scale.y = .01 + .06 * m; tongue.position.y = -.09 * m; teeth.visible = m > .22 || smile > .5; teeth.position.y = .015 + .1 * m;
    } };
}
