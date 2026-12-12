# Prop models (public/onope/models)

The 3D props in the izakaya game (vending machines, street trees, utility poles, parked bicycles and scooters,
recycling bins, the bus stop, potted plants, liquor bottles, the beer server, counter stools, the ambulance
stretcher, the houseplant at home) come from the free asset library https://3d.freegameui.net .
Its models are CC0 (public domain): free for commercial use, no credit required.

`build-props.mjs` turns the downloaded kits into the small files the game loads: it picks the variants the game
uses, centres each one (x/z centre at 0, bottom at y = 0), simplifies the meshes, drops the normal /
occlusion / metal-roughness maps (the game draws them with its own materials), shrinks the textures to WebP and
quantises the vertex data.

## Rebuilding

1. Download each kit's GLB (the "GLB" button on its page) into one folder, named `<kit>.glb`:

| kit | page |
|---|---|
| `town-vending-machine` | https://3d.freegameui.net/models/town-vending-machine |
| `town-street-tree-kit` | https://3d.freegameui.net/models/town-street-tree-kit |
| `japan-town-utility-pole-kit-astra-v001` | https://3d.freegameui.net/models/japan-town-utility-pole-kit-astra-v001 |
| `town-parked-bicycle-kit` | https://3d.freegameui.net/models/town-parked-bicycle-kit |
| `town-parked-scooter` | https://3d.freegameui.net/models/town-parked-scooter |
| `town-recycling-bin-kit` | https://3d.freegameui.net/models/town-recycling-bin-kit |
| `town-alley-potted-plant-cluster` | https://3d.freegameui.net/models/town-alley-potted-plant-cluster |
| `town-bus-stop-kit` | https://3d.freegameui.net/models/town-bus-stop-kit |
| `restaurant-draft-beer-server` | https://3d.freegameui.net/models/restaurant-draft-beer-server |
| `restaurant-liquor-bottles` | https://3d.freegameui.net/models/restaurant-liquor-bottles |
| `restaurant-counter-stools` | https://3d.freegameui.net/models/restaurant-counter-stools |
| `room-houseplant-kit` | https://3d.freegameui.net/models/room-houseplant-kit |
| `hospital-stretcher-kit` | https://3d.freegameui.net/models/hospital-stretcher-kit |

2. Install the tools outside the game's dependencies and run the script:

```sh
mkdir -p /tmp/props && cd /tmp/props
npm i --no-save @gltf-transform/core@4 @gltf-transform/extensions@4 @gltf-transform/functions@4 meshoptimizer sharp
node /path/to/repo/tools/props/build-props.mjs <kit folder> /path/to/repo/public/onope/models [key,key,...]
```

## In the game

`PROP_KEYS` in `public/onope/index.html` lists the files to load. They load in the background from the title
screen; the town build waits for them (up to 9 s) and every placement falls back to the original hand-built
look when a model is missing, so the game never depends on them. They are looks only: collision boxes and
everything in the shared two-player state stay the same whether or not a model loaded.
