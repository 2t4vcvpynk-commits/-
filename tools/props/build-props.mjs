// Builds public/onope/models/*.glb from the CC0 kits of https://3d.freegameui.net (see README.md here).
// usage: node build-props.mjs <dir with the downloaded kit .glb files> <output dir> [key,key,...]
// Each output GLB holds one root node per variant, each re-centred (x/z centre at 0, bottom at y=0),
// simplified, with only the base-colour / emissive textures kept (the game draws with Lambert materials).
import { NodeIO, getBounds } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { prune, dedup, weld, join, simplify, textureCompress, resample, quantize } from '@gltf-transform/functions';
import { MeshoptSimplifier } from 'meshoptimizer';
import sharp from 'sharp';
import fs from 'node:fs';

const RAW = process.argv[2], OUT = process.argv[3], only = process.argv[4] ? new Set(process.argv[4].split(',')) : null;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS);
const SMALL = /Bolt|Clip|Ferrule|Cable|Bell|Pad|Screw|Rivet|Nut|Anchor|Washer|Spoke/i;

// key: [kit, {variant: regex}, {ratio, tex, drop}]
const SPEC = {
  vending: ['town-vending-machine', { VMR: '^VMR_', VMW: '^VMW_', VMB: '^VMB_' }, { ratio: .6, tex: 512 }],
  tree: ['town-street-tree-kit', { TDW: '^TDW_.*_LOD1$', TGK: '^TGK_.*_LOD1$' }, { ratio: 1, tex: 512 }],
  upole: ['japan-town-utility-pole-kit-astra-v001', { P: '^UtilityPole' }, { ratio: .6, tex: 256, drop: true }],
  bike: ['town-parked-bicycle-kit', { MCB: '^MCB_', MCK: '^MCK_', MCP: '^MCP_', MCR: '^MCR_' }, { ratio: .2, err: .006, tex: 256, drop: true }],
  scooter: ['town-parked-scooter', { SCA: '^SCA_', SCB: '^SCB_' }, { ratio: .22, err: .006, tex: 256, drop: true }],
  bin: ['town-recycling-bin-kit', { SORT: '^SORT', CYL: '^CYL' }, { ratio: .6, tex: 256 }],
  busstop: ['town-bus-stop-kit', { POLE: '^POLE', BENCH: '^BENCH' }, { ratio: .7, tex: 256 }],
  plant: ['town-alley-potted-plant-cluster', { PSG: '^PSG', PMS: '^PMS', PLB: '^PLB' }, { ratio: .45, err: .004, tex: 256 }],
  bottle: ['restaurant-liquor-bottles', { B00: '^B00_', B01: '^B01_', B02: '^B02_', B10: '^B10_', B11: '^B11_', B12: '^B12_' }, { ratio: .6, tex: 256 }],
  beer: ['restaurant-draft-beer-server', { DS: '^DS' }, { ratio: .7, tex: 256 }],
  stool: ['restaurant-counter-stools', { ST: '^ST' }, { ratio: .6, tex: 256 }],
  stretcher: ['hospital-stretcher-kit', { AST: '^AST_' }, { ratio: .4, tex: 256, drop: true }],
  hplant: ['room-houseplant-kit', { HPF: '^HPF' }, { ratio: .6, tex: 256 }],
};

function topNodes(doc) {
  const sc = doc.getRoot().getDefaultScene() || doc.getRoot().listScenes()[0];
  let k = sc.listChildren();
  while (k.length === 1 && k[0].listChildren().length) k = k[0].listChildren();
  return { sc, k };
}

for (const [key, [kit, vars, opt]] of Object.entries(SPEC)) {
  if (only && !only.has(key)) continue;
  const doc = await io.read(`${RAW}/${kit}.glb`);
  const { sc, k } = topNodes(doc);
  const keep = new Set();
  const groups = [];
  for (const [vn, re] of Object.entries(vars)) {
    const R = new RegExp(re);
    const ns = k.filter(n => R.test(n.getName()) && !(opt.drop && SMALL.test(n.getName())));
    if (!ns.length) { console.warn(`!! ${key}/${vn}: no nodes`); continue; }
    ns.forEach(n => n.traverse(c => keep.add(c)));
    groups.push([vn, ns]);
  }
  // bake each kept node's world transform, re-parent under its variant root, centre the variant
  const roots = [];
  for (const [vn, ns] of groups) {
    const mats = ns.map(n => n.getWorldMatrix());
    let mn = [1e9, 1e9, 1e9], mx = [-1e9, -1e9, -1e9];
    for (const n of ns) { const b = getBounds(n); for (let i = 0; i < 3; i++) { mn[i] = Math.min(mn[i], b.min[i]); mx[i] = Math.max(mx[i], b.max[i]); } }
    const V = doc.createNode(vn).setTranslation([-(mn[0] + mx[0]) / 2, -mn[1], -(mn[2] + mx[2]) / 2]);
    ns.forEach((n, i) => { n.setMatrix(mats[i]); V.addChild(n); });
    roots.push([V, mx.map((v, i) => v - mn[i])]);
  }
  for (const c of sc.listChildren()) sc.removeChild(c);
  // drop everything that was not kept (wrappers, other variants)
  for (const n of doc.getRoot().listNodes()) if (!keep.has(n) && !roots.some(([V]) => V === n)) n.dispose();
  // a container node per variant at the scene root, with the centring offset pushed one level down
  for (const [V] of roots) { const W = doc.createNode(V.getName()); const t = V.getTranslation(); V.setName(V.getName() + '_o'); W.addChild(V); sc.addChild(W); V.setTranslation(t); }
  // Lambert in the game: no normal / occlusion / metal-roughness maps
  for (const m of doc.getRoot().listMaterials()) { m.setNormalTexture(null); m.setOcclusionTexture(null); m.setMetallicRoughnessTexture(null); m.setMetallicFactor(0); m.setRoughnessFactor(1); }
  await doc.transform(
    prune(), dedup(), resample(), weld(),
    join({ keepNamed: false }),
    simplify({ simplifier: MeshoptSimplifier, ratio: opt.ratio, error: opt.err || 0.0015, lockBorder: false }),
    prune(),
    textureCompress({ encoder: sharp, targetFormat: 'webp', resize: [opt.tex, opt.tex], quality: 80 }),
    quantize({ quantizePosition: 14, quantizeNormal: 10, quantizeTexcoord: 12, quantizeColor: 8 }),
  );
  // drop extensions three r128 does not use
  for (const e of doc.getRoot().listExtensionsUsed()) if (!/EXT_texture_webp|KHR_texture_transform|KHR_materials_emissive_strength|KHR_mesh_quantization/.test(e.extensionName)) e.dispose();
  await io.write(`${OUT}/${key}.glb`, doc);
  let tris = 0; doc.getRoot().listMeshes().forEach(m => m.listPrimitives().forEach(p => { const i = p.getIndices(); tris += (i ? i.getCount() : p.getAttribute('POSITION').getCount()) / 3; }));
  console.log(`${key.padEnd(10)} ${(fs.statSync(`${OUT}/${key}.glb`).size / 1024).toFixed(0).padStart(5)} KB  tris=${tris}  ${roots.map(([V, s]) => V.getName().replace('_o', '') + '[' + s.map(v => v.toFixed(2)).join('x') + ']').join(' ')}`);
}
