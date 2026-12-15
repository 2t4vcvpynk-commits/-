# Prop models (public/onope/models)

The 3D props in the izakaya game (vending machines, street trees, utility poles, parked bicycles and scooters,
recycling bins, the bus stop, potted plants, liquor bottles, the beer server, counter stools, the ambulance
stretcher; the flat's bed, low table, cushion, rug, TV and TV board, microwave, dish rack, bin, toilet and doormat, bookshelf, laundry basket, air purifier and coat stand; the staff room's office chairs and the paper lanterns over the counter;
the izakaya's zashiki tables and cushions, dining tables and chairs, pendant lamps, register, umbrella stand, rice
cooker and kitchen bowls; the rideable bicycle and the player's car; the town's residential streetlights, four houses and the stations'
automatic ticket gates; the traffic and pedestrian signals, taxis and a kei truck, benches, kerb posts, garden
walls, the coin parking's pay machine and lock plates, the stations' fare machines and
platform benches, the izakaya's kitchen hood and cold table; the ramen shop's noodle boiler, range, work table, sink, reach-in fridge, condiments and glasses, the salon's sofa, the police station's desk and lockers; and the street furniture added to the town: a post
box, a phone booth, a traffic mirror, an ATM, capsule-toy machines, a garbage cage and a roadside jizo) come from the free asset library https://3d.freegameui.net .
Its models are CC0 (public domain): free for commercial use, no credit required.

`build-props.mjs` turns the downloaded kits into the small files the game loads: it picks the variants the game
uses, centres each one (x/z centre at 0, bottom at y = 0), simplifies the meshes, drops the normal /
occlusion / metal-roughness maps (the game draws them with its own materials), shrinks the textures to WebP and
quantises the vertex data. Kits marked `rig` (the bicycle, the car, the TV, the streetlight, the pedestrian signal, the taxi) keep their parts in one shared frame with
each part's root on its pivot (wheel and crank centres, the steering axis, the door hinge), so the game can move them.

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
| `room-bed-kit` | https://3d.freegameui.net/models/room-bed-kit |
| `room-table-kit` | https://3d.freegameui.net/models/room-table-kit |
| `room-floor-cushion-kit` | https://3d.freegameui.net/models/room-floor-cushion-kit |
| `room-rug-kit` | https://3d.freegameui.net/models/room-rug-kit |
| `room-flat-tv-kit` | https://3d.freegameui.net/models/room-flat-tv-kit |
| `room-tv-board-kit` | https://3d.freegameui.net/models/room-tv-board-kit |
| `room-microwave-kit` | https://3d.freegameui.net/models/room-microwave-kit |
| `room-trash-bin-kit` | https://3d.freegameui.net/models/room-trash-bin-kit |
| `room-dish-rack-kit` | https://3d.freegameui.net/models/room-dish-rack-kit |
| `room-toilet-kit` | https://3d.freegameui.net/models/room-toilet-kit |
| `room-doormat-kit` | https://3d.freegameui.net/models/room-doormat-kit |
| `room-open-shelf-kit` | https://3d.freegameui.net/models/room-open-shelf-kit |
| `room-laundry-basket-kit` | https://3d.freegameui.net/models/room-laundry-basket-kit |
| `room-air-purifier-kit` | https://3d.freegameui.net/models/room-air-purifier-kit |
| `room-coat-rack-kit` | https://3d.freegameui.net/models/room-coat-rack-kit |
| `office-oa-chair-kit` | https://3d.freegameui.net/models/office-oa-chair-kit |
| `period-paper-lantern-kit` | https://3d.freegameui.net/models/period-paper-lantern-kit |
| `restaurant-zashiki-low-table-zabuton` | https://3d.freegameui.net/models/restaurant-zashiki-low-table-zabuton |
| `restaurant-dining-chairs` | https://3d.freegameui.net/models/restaurant-dining-chairs |
| `restaurant-booth-seat-dining-table` | https://3d.freegameui.net/models/restaurant-booth-seat-dining-table |
| `restaurant-enamel-pendant-lamp` | https://3d.freegameui.net/models/restaurant-enamel-pendant-lamp |
| `restaurant-register-ticket-machine` | https://3d.freegameui.net/models/restaurant-register-ticket-machine |
| `restaurant-fryer-noodle-boiler` | https://3d.freegameui.net/models/restaurant-fryer-noodle-boiler |
| `restaurant-gas-range-griddle` | https://3d.freegameui.net/models/restaurant-gas-range-griddle |
| `restaurant-stainless-worktable` | https://3d.freegameui.net/models/restaurant-stainless-worktable |
| `restaurant-commercial-sink-dishwasher` | https://3d.freegameui.net/models/restaurant-commercial-sink-dishwasher |
| `restaurant-reach-in-refrigerator-cooler` | https://3d.freegameui.net/models/restaurant-reach-in-refrigerator-cooler |
| `restaurant-condiment-containers` | https://3d.freegameui.net/models/restaurant-condiment-containers |
| `restaurant-drinkware` | https://3d.freegameui.net/models/restaurant-drinkware |
| `office-locker-kit` | https://3d.freegameui.net/models/office-locker-kit |
| `office-steel-desk-kit` | https://3d.freegameui.net/models/office-steel-desk-kit |
| `room-sofa-kit` | https://3d.freegameui.net/models/room-sofa-kit |
| `room-mirror-stand-kit` | https://3d.freegameui.net/models/room-mirror-stand-kit |
| `room-washstand-kit` | https://3d.freegameui.net/models/room-washstand-kit |
| `restaurant-bar-back-shelf` | https://3d.freegameui.net/models/restaurant-bar-back-shelf |
| `restaurant-entrance-accessories` | https://3d.freegameui.net/models/restaurant-entrance-accessories |
| `restaurant-rice-cooker-set` | https://3d.freegameui.net/models/restaurant-rice-cooker-set |
| `restaurant-tableware` | https://3d.freegameui.net/models/restaurant-tableware |
| `town-parked-kei-car` | https://3d.freegameui.net/models/town-parked-kei-car |
| `tokyo-streetlight-kit` | https://3d.freegameui.net/models/tokyo-streetlight-kit |
| `house-suburban-a-kit` | https://3d.freegameui.net/models/house-suburban-a-kit |
| `house-tokyo-box-b-kit` | https://3d.freegameui.net/models/house-tokyo-box-b-kit |
| `town-station-ticket-gate-kit` | https://3d.freegameui.net/models/town-station-ticket-gate-kit |
| `tokyo-vehicle-signal-kit` | https://3d.freegameui.net/models/tokyo-vehicle-signal-kit |
| `japan-pedestrian-signal-kit` | https://3d.freegameui.net/models/japan-pedestrian-signal-kit |
| `tokyo-taxi-sedan-kit` | https://3d.freegameui.net/models/tokyo-taxi-sedan-kit |
| `town-parked-kei-truck` | https://3d.freegameui.net/models/town-parked-kei-truck |
| `town-park-furniture-kit` | https://3d.freegameui.net/models/town-park-furniture-kit |
| `railway-platform-bench-kit` | https://3d.freegameui.net/models/railway-platform-bench-kit |
| `town-station-ticket-machine-kit` | https://3d.freegameui.net/models/town-station-ticket-machine-kit |
| `restaurant-exhaust-hood` | https://3d.freegameui.net/models/restaurant-exhaust-hood |
| `restaurant-refrigerated-prep-counter` | https://3d.freegameui.net/models/restaurant-refrigerated-prep-counter |
| `town-concrete-block-wall-kit` | https://3d.freegameui.net/models/town-concrete-block-wall-kit |
| `town-street-post-box-kit` | https://3d.freegameui.net/models/town-street-post-box-kit |
| `town-convex-traffic-mirror` | https://3d.freegameui.net/models/town-convex-traffic-mirror |
| `town-public-phone-booth-kit` | https://3d.freegameui.net/models/town-public-phone-booth-kit |
| `town-roadside-jizo-hokora` | https://3d.freegameui.net/models/town-roadside-jizo-hokora |
| `town-garbage-collection-cage` | https://3d.freegameui.net/models/town-garbage-collection-cage |
| `town-standalone-atm-kiosk` | https://3d.freegameui.net/models/town-standalone-atm-kiosk |
| `town-capsule-toy-machine-bank` | https://3d.freegameui.net/models/town-capsule-toy-machine-bank |
| `town-parking-lot-equipment-kit` | https://3d.freegameui.net/models/town-parking-lot-equipment-kit |
| `town-bollard-car-stop-kit` | https://3d.freegameui.net/models/town-bollard-car-stop-kit |
| `town-shotengai-decorative-streetlight` | https://3d.freegameui.net/models/town-shotengai-decorative-streetlight |
| `japan-road-sign-kit` | https://3d.freegameui.net/models/japan-road-sign-kit |
| `town-outdoor-smoking-area-kit` | https://3d.freegameui.net/models/town-outdoor-smoking-area-kit |
| `town-sidewalk-standalone-bench` | https://3d.freegameui.net/models/town-sidewalk-standalone-bench |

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

## Road decals (`decals.webp`)

The road stickers (an asphalt crack, a sealed patch, the kerb drain grate and four manhole covers) are CC0 decals
from https://3d.freegameui.net/en/decals , each cropped to its visible part and packed into one 1024×512 atlas:
top row crack (256), patch (256, darkened to sit on the game's asphalt), grate (512); bottom row the four covers
(256 each). Sources: `asphalt-wear-crack-oil`, `asphalt-crack-sealant-patch`,
`curb-drain-slot-grate-galvanized-fresh-printed`, `manhole-cover-sewage-kanji-muddy`,
`manhole-cover-storm-drain-kanji-weathered`, `manhole-cover-tortoise-shell-cast-iron-worn`,
`manhole-cover-water-supply-kanji-fresh` (the manhole ones carry a `-night-20261012-235134` suffix on the site).
