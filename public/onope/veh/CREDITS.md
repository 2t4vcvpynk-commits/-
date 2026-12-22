# veh/ — the car and the city bicycle

Original designs made for this game (no real maker's car or bicycle was copied): shaped as signed-distance fields in Python,
cut into panels, simplified, and shaded with ray-traced ambient occlusion. No third-party models or textures are used.

- `car.bin`, `bike.bin` — gzip: u32 header length, JSON header (parts, pivots, label quads), then per part position u16×4, normal i8×4,
  colour+occlusion u8×4, roughness/metal/coat/slot u8×4 and indices. Read by `vkLoad` in `index.html`.
- `car_l.webp` number plates and button labels, `car_s.webp` / `bike_s.webp` soft ground shadows.

Raise `VKV` in `index.html` with every change here (phones keep the files for a day).
