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
  // the flat
  hbed: ['room-bed-kit', { BST: '^BDST_' }, { ratio: .7, tex: 512 }],
  hlt: ['room-table-kit', { LT: '^LT_' }, { ratio: .8, tex: 512 }],
  hcush: ['room-floor-cushion-kit', { ZB: '^ZB_' }, { ratio: .6, tex: 256 }],
  hrug: ['room-rug-kit', { RGR: '^RGR_' }, { ratio: 1, tex: 512 }],
  htv: ['room-flat-tv-kit', { TV43: { re: '^TV43_', ex: 'Screen$' }, SCR: { re: '^TV43_Screen$', pivot: 'c' } }, { ratio: .8, tex: 256, rig: true }], // the game draws the picture
  hboard: ['room-tv-board-kit', { TO: '^TO_' }, { ratio: .8, tex: 512 }],
  hmicro: ['room-microwave-kit', { MWO: '^MWO_' }, { ratio: .6, tex: 256 }],
  htrash: ['room-trash-bin-kit', { BPS: '^BPS_' }, { ratio: .7, tex: 256 }],
  hdish: ['room-dish-rack-kit', { DR: '^DR_' }, { ratio: .6, tex: 256 }],
  htoilet: ['room-toilet-kit', { TKC: '^TKC_' }, { ratio: .6, tex: 256 }],
  hmat: ['room-doormat-kit', { GM: '^GM_' }, { ratio: 1, tex: 256 }],
  hshelf: ['room-open-shelf-kit', { OSW: '^OSW_' }, { ratio: .6, tex: 512 }],
  hlaundry: ['room-laundry-basket-kit', { LO: '^LO_' }, { ratio: .6, tex: 256 }],
  hpur: ['room-air-purifier-kit', { AP: '^AP_' }, { ratio: .6, tex: 256 }],
  hcoat: ['room-coat-rack-kit', { CRP: '^CRP_' }, { ratio: .5, tex: 256 }],
  ochair: ['office-oa-chair-kit', { LB: '^LB_' }, { ratio: .35, err: .004, tex: 256 }],
  plant2: ['period-paper-lantern-kit', { OD: '^OD_' }, { ratio: .15, err: .004, tex: 256 }],
  // the izakaya
  zlt: ['restaurant-zashiki-low-table-zabuton', { LT4: '^LT4_' }, { ratio: .8, tex: 512 }],
  chair: ['restaurant-dining-chairs', { DN: '^DN_' }, { ratio: .5, tex: 256 }],
  dtable: ['restaurant-booth-seat-dining-table', { DT: '^DT_' }, { ratio: .8, tex: 512 }],
  pendant: ['restaurant-enamel-pendant-lamp', { EP: '^EP320_' }, { ratio: .7, tex: 256 }],
  pos: ['restaurant-register-ticket-machine', { POS: '^POS_' }, { ratio: .6, tex: 256 }],
  umb: ['restaurant-entrance-accessories', { UR: '^UR_' }, { ratio: .7, tex: 256 }],
  rcook: ['restaurant-rice-cooker-set', { ER: '^ER_' }, { ratio: .5, tex: 256 }],
  bowl: ['restaurant-tableware', { BOWL: '^BOWL', RDB: '^RDB' }, { ratio: .5, tex: 256 }],
  // shop interiors: the ramen kitchen, the salon, the police station
  nboil: ['restaurant-fryer-noodle-boiler', { NB: '^NB_', FR: '^FR_' }, { ratio: .5, tex: 256 }],
  grange: ['restaurant-gas-range-griddle', { RG: '^RG_', GD: '^GD_' }, { ratio: .5, tex: 256 }],
  wtable: ['restaurant-stainless-worktable', { WT15: '^WT1500G_', WT12: '^WT1200G_' }, { ratio: .6, tex: 256 }],
  ksink: ['restaurant-commercial-sink-dishwasher', { SNK: '^SNK_', S2: '^S2_' }, { ratio: .6, tex: 256 }],
  rfrig: ['restaurant-reach-in-refrigerator-cooler', { RF: '^RF_', BC: '^BC_' }, { ratio: .6, tex: 256 }],
  cond: ['restaurant-condiment-containers', { SS: '^SS_', PEPPER: '^PEPPER_', JCP: '^JCP_', SAU: '^SAU_', CT: '^CT_' }, { ratio: .5, tex: 256 }],
  dware: ['restaurant-drinkware', { GLASS: '^GLASS', CARAFE: '^CARAFE', YN: '^YN_' }, { ratio: .5, tex: 256 }],
  locker: ['office-locker-kit', { L6: '^L6_', L1: '^L1_' }, { ratio: .6, tex: 256 }],
  sdesk: ['office-steel-desk-kit', { ODD: '^ODD_' }, { ratio: .15, err: .004, tex: 256 }],
  sofa: ['room-sofa-kit', { SF2: '^SF2_', SF3: '^SF3_' }, { ratio: .6, tex: 512 }],
  mstand: ['room-mirror-stand-kit', { SL: '^SL_', SG: '^SG_' }, { ratio: .6, tex: 256 }],
  wstand: ['room-washstand-kit', { W75: '^W75_', W90: '^W90_' }, { ratio: .6, tex: 256 }],
  bshelf: ['restaurant-bar-back-shelf', { BB: '^BB_' }, { ratio: .6, tex: 256 }],
  // the rideable ママチャリ: one shared frame; wheels and cranks pivot on their own centre, the front (bars, basket) on the front axle
  mbike: ['town-parked-bicycle-kit', {
    FR: { re: '^MCB_', ex: 'Front|Fork|Handlebar|Grips|BrakeLevers|Bell|Lamp|Rear(Tyre|Rim|Spokes|Hub)$|Cranks|Pedals|Cable|Ferrule|Clip' },
    FT: { re: '^MCB_(Front(Basket|BasketStays|Brake|Fender|FenderStays)|Fork|Handlebar|Grips|BrakeLevers|Bell|LampBody)$', pivot: { at: 'FW', y: 0 } },
    LAMP: { re: '^MCB_LampLens$', pivot: { at: 'FW', y: 0 } },
    FW: { re: '^MCB_Front(Tyre|Rim|Spokes|Hub)$', pivot: 'c' },
    RW: { re: '^MCB_Rear(Tyre|Rim|Spokes|Hub)$', pivot: 'c' },
    CR: { re: '^MCB_(Cranks|Pedals)$', pivot: 'c' },
  }, { ratio: .5, err: .003, tex: 512, rig: true }],
  // the player's car: a kei van; body / driver door / lamps / wheels split so the game can animate and light them
  kcar: ['town-parked-kei-car', {
    BODY: { re: '^KCA_', ex: 'Door[LR]$|Tyre|WheelCover|Lens(Headlamps|Tail|Reverse|FrontTurn)$|Interior(Dash|Seats|SeatRails|GearLever|Pedals)$|Body_Paint$' },
    PAINT: { re: '^KCA_Body_Paint$' },
    DOOR: { re: '^KCA_DoorL$', pivot: 'hinge' },
    DOORP: { re: '^KCA_DoorR$' },
    HL: { re: '^KCA_LensHeadlamps$' }, DRL: { re: '^KCA_LensFrontTurn$' }, TL: { re: '^KCA_LensTail$' }, RV: { re: '^KCA_LensReverse$' },
    WFL: { re: '^KCA_(Tyre|WheelCover|WheelCoverSlots)FL$', pivot: 'c' }, WFR: { re: '^KCA_(Tyre|WheelCover|WheelCoverSlots)FR$', pivot: 'c' },
    WRL: { re: '^KCA_(Tyre|WheelCover|WheelCoverSlots)RL$', pivot: 'c' }, WRR: { re: '^KCA_(Tyre|WheelCover|WheelCoverSlots)RR$', pivot: 'c' },
  }, { ratio: .55, err: .002, tex: 1024, rig: true }],
  // the town: residential streetlight (the lens lights up at night), two houses, the station's automatic gates
  slamp: ['tokyo-streetlight-kit', { POLE: { re: '^RL_', ex: 'Lens$' }, LENS: { re: '^RL_Lens$', pivot: 'c' }, BASE: { re: '^RL_BasePlate$', pivot: 'c' } }, { ratio: .6, tex: 256, rig: true }],
  house: ['house-suburban-a-kit', { SUB: '^House' }, { ratio: .8, tex: 512 }],
  house2: ['house-tokyo-box-b-kit', { BOX: '^BoxB_' }, { ratio: .8, tex: 512 }],
  gate: ['town-station-ticket-gate-kit', { AGC: '^AGC_', AGE: '^AGE_' }, { ratio: .6, tex: 256 }],
  // signals: the pole and the head housing (the game draws the lamps); a pedestrian signal (pole + head in one frame)
  vsig: ['tokyo-vehicle-signal-kit', { POLE: '^VP_', HEAD: { re: '^VH_', ex: 'Lens(Green|Amber|Red)$' } }, { ratio: .6, tex: 256 }],
  psig: ['japan-pedestrian-signal-kit', { POLE: '^PP_', HEAD: '^PPH_' }, { ratio: .6, tex: 256, rig: true }],
  // parked vehicles: the taxi (with its roof sign, kept in place) and a kei truck
  taxi: ['tokyo-taxi-sedan-kit', { SD: { re: '^SD_', ex: 'Seat|Pedal|Gear|Steering|Tunnel|Headrest|Dashboard|InstrumentHood|CabinFloor|LuggageFloor' }, AN: '^AN_' }, { ratio: .3, err: .002, tex: 512, rig: true }],
  ktruck: ['town-parked-kei-truck', { KTA: '^KTA_' }, { ratio: .3, err: .002, tex: 512 }],
  // benches: park benches (with back / backless), a three-seat platform bench
  pbench: ['town-park-furniture-kit', { BNP: '^BNP_', BND: '^BND_' }, { ratio: .6, tex: 256 }],
  rbench: ['railway-platform-bench-kit', { B3: '^B3_' }, { ratio: .35, tex: 256 }],
  tvm: ['town-station-ticket-machine-kit', { TVM: '^TVM_' }, { ratio: .6, tex: 512 }],
  // the izakaya kitchen: wall hood over the fryer, under-counter cold table
  khood: ['restaurant-exhaust-hood', { EH: '^EH1500W' }, { ratio: .8, tex: 256 }],
  kcold: ['restaurant-refrigerated-prep-counter', { CT: '^CT_' }, { ratio: .8, tex: 256 }],
  // garden walls and the court fence
  bwall: ['town-concrete-block-wall-kit', { L: '^BW5L_', S: '^BW5S_' }, { ratio: 1, tex: 256 }],
  // street furniture added to the town
  postbox: ['town-street-post-box-kit', { PBR: '^PBR_' }, { ratio: .4, tex: 256 }],
  cmirror: ['town-convex-traffic-mirror', { M: '^Mirror' }, { ratio: .5, tex: 256 }],
  phone: ['town-public-phone-booth-kit', { PGB: '^PGB_' }, { ratio: .35, tex: 256 }],
  jizo: ['town-roadside-jizo-hokora', { JZH: '^JZH_' }, { ratio: .3, tex: 512 }],
  gcage: ['town-garbage-collection-cage', { C: '^Cage' }, { ratio: .6, tex: 256 }],
  atm: ['town-standalone-atm-kiosk', { ATM: '^ATM_' }, { ratio: .5, tex: 512 }],
  gacha: ['town-capsule-toy-machine-bank', { CTS: '^CTS_' }, { ratio: .5, tex: 512 }],
  plot: ['town-parking-lot-equipment-kit', { PAY: '^PAY_', SIGN: '^SIGN_', GATE: '^GATE_', LOCK: '^LOCKDN_' }, { ratio: .8, tex: 256 }],
  bollard: ['town-bollard-car-stop-kit', { BFW: '^BFW_' }, { ratio: .5, tex: 256 }],
  // shopping-street lamps (lantern + banner the game paints; a twin-globe one), the road-sign kit (pole + nine plates hung on it),
  // a station smoking area (partitions, entrance, sign, ashtray), sidewalk benches
  slight2: ['town-shotengai-decorative-streetlight', {
    BN: { re: '^BN_', ex: 'LanternGlass|BannerCloth', pivot: { at: 'BN', y: 0 } }, BNG: { re: '^BN_LanternGlass$', pivot: { at: 'BN', y: 0 } }, BNB: { re: '^BN_BannerCloth$', pivot: { at: 'BN', y: 0 } },
    TW: { re: '^TW_', ex: 'Globe', pivot: { at: 'TW', y: 0 } }, TWG: { re: '^TW_Globe', pivot: { at: 'TW', y: 0 } },
  }, { ratio: .3, err: .003, tex: 256, rig: true, keepUV: true }],
  rsign: ['japan-road-sign-kit', Object.fromEntries([['POLE', { re: '^Sign(Pole|Foot|Band|Bolt)', pivot: { at: 'POLE', y: 0 } }],
    ...[0, 1, 2, 3, 4, 5, 6, 7, 8].map(k => ['F' + k, { re: `^Sign(Board|Face|Rail)${k}(_|$)`, pivot: { at: 'POLE', y: 0 } }])]), { ratio: .5, err: .003, tex: 256, rig: true }],
  smoke: ['town-outdoor-smoking-area-kit', { ATR: '^ATR_', ATS: '^ATS_', SPS: '^SPS_', SPE: '^SPE_', SPC: '^SPC_', SSF: '^SSF_' }, { ratio: .6, tex: 256 }],
  sbench: ['town-sidewalk-standalone-bench', { BWA: '^BWA_', BWD: '^BWD_', BRA: '^BRA_' }, { ratio: .6, tex: 256 }],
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
  for (const [vn, spec] of Object.entries(vars)) {
    const vs = typeof spec === 'string' ? { re: spec } : spec, R = new RegExp(vs.re), X = vs.ex ? new RegExp(vs.ex) : null;
    const ns = k.filter(n => R.test(n.getName()) && !(X && X.test(n.getName())) && !(opt.drop && SMALL.test(n.getName())));
    if (!ns.length) { console.warn(`!! ${key}/${vn}: no nodes`); continue; }
    ns.forEach(n => n.traverse(c => keep.add(c)));
    groups.push([vn, ns, vs]);
  }
  // bake each kept node's world transform, re-parent under its variant root, centre the variant
  const roots = [];
  const bnds = ns => { let mn = [1e9, 1e9, 1e9], mx = [-1e9, -1e9, -1e9]; for (const n of ns) { const b = getBounds(n); for (let i = 0; i < 3; i++) { mn[i] = Math.min(mn[i], b.min[i]); mx[i] = Math.max(mx[i], b.max[i]); } } return [mn, mx]; };
  // rig: every variant shares one frame (the whole set centred on x/z, bottom at 0); the variant's root sits on its pivot
  const [RMN, RMX] = bnds(groups.flatMap(g => g[1])), RO = [-(RMN[0] + RMX[0]) / 2, -RMN[1], -(RMN[2] + RMX[2]) / 2];
  const gb = Object.fromEntries(groups.map(([vn, ns]) => [vn, bnds(ns)]));
  for (const [vn, ns, vs] of groups) {
    const mats = ns.map(n => n.getWorldMatrix());
    const [mn, mx] = gb[vn];
    let tr = [-(mn[0] + mx[0]) / 2, -mn[1], -(mn[2] + mx[2]) / 2], piv = [0, 0, 0];
    if (opt.rig) {
      const c = ([a, b]) => a.map((v, i) => (v + b[i]) / 2 + RO[i]);
      if (vs.pivot === 'c') piv = c(gb[vn]);
      else if (vs.pivot === 'hinge') { const q = c(gb[vn]); piv = [q[0], 0, mx[2] + RO[2]]; } // door: front edge (+z in the kit), at the ground
      else if (vs.pivot && vs.pivot.at) { const q = c(gb[vs.pivot.at]); piv = [q[0], vs.pivot.y ?? q[1], q[2]]; }
      tr = RO.map((v, i) => v - piv[i]);
    }
    const V = doc.createNode(vn).setTranslation(tr);
    ns.forEach((n, i) => { n.setMatrix(mats[i]); V.addChild(n); });
    roots.push([V, mx.map((v, i) => v - mn[i]), piv]);
  }
  for (const c of sc.listChildren()) sc.removeChild(c);
  // drop everything that was not kept (wrappers, other variants)
  for (const n of doc.getRoot().listNodes()) if (!keep.has(n) && !roots.some(([V]) => V === n)) n.dispose();
  // a container node per variant at the scene root, with the centring offset pushed one level down
  for (const [V, , piv] of roots) { const W = doc.createNode(V.getName()).setTranslation(piv); const t = V.getTranslation(); V.setName(V.getName() + '_o'); W.addChild(V); sc.addChild(W); V.setTranslation(t); }
  // Lambert in the game: no normal / occlusion / metal-roughness maps
  for (const m of doc.getRoot().listMaterials()) { m.setNormalTexture(null); m.setOcclusionTexture(null); m.setMetallicRoughnessTexture(null); m.setMetallicFactor(0); m.setRoughnessFactor(1); }
  const pr = () => prune(opt.keepUV ? { keepAttributes: true } : {}); // keepUV: a plain material the game re-textures (the banner) keeps its UVs
  await doc.transform(
    pr(), dedup(), resample(), weld(),
    join({ keepNamed: false }),
    simplify({ simplifier: MeshoptSimplifier, ratio: opt.ratio, error: opt.err || 0.0015, lockBorder: false }),
    pr(),
    textureCompress({ encoder: sharp, targetFormat: 'webp', resize: [opt.tex, opt.tex], quality: 80 }),
    quantize({ quantizePosition: 14, quantizeNormal: 10, quantizeTexcoord: 12, quantizeColor: 8 }),
  );
  // drop extensions three r128 does not use
  for (const e of doc.getRoot().listExtensionsUsed()) if (!/EXT_texture_webp|KHR_texture_transform|KHR_materials_emissive_strength|KHR_mesh_quantization/.test(e.extensionName)) e.dispose();
  await io.write(`${OUT}/${key}.glb`, doc);
  let tris = 0; doc.getRoot().listMeshes().forEach(m => m.listPrimitives().forEach(p => { const i = p.getIndices(); tris += (i ? i.getCount() : p.getAttribute('POSITION').getCount()) / 3; }));
  console.log(`${key.padEnd(10)} ${(fs.statSync(`${OUT}/${key}.glb`).size / 1024).toFixed(0).padStart(5)} KB  tris=${tris}  ${roots.map(([V, s]) => V.getName().replace('_o', '') + '[' + s.map(v => v.toFixed(2)).join('x') + ']').join(' ')}`);
}
