# Forklift Cikarang

The 3D portfolio of Asep Irfan Setiawan: scroll to ride a forklift from Garut to Cikarang, or take the wheel.

- `blender/world.py` models the world and bakes its light (`python world.py --res 2048 --spp 12`, needs the `bpy` package)
- `blender/actors.py` rigs and animates everything that moves by itself (driver with IK arms, chicken, cloth flags, robot, crane, cabinet, crate lid), saves `actors.blend` and exports named clips; pack with `pack_actors.mjs`
- `blender/finish.py` denoises the bakes to WebP, `blender/pack.mjs` compresses the glb
- `web/` is the page: `page.js` (words, stops, project sheets), `stage.js` (driving, physics, camera), `data.js` (projects from asepirfans.web.id)

The idea of driving through a portfolio comes from Bruno Simon (bruno-simon.com, github.com/brunosimon/folio-2025, MIT). No code or models of his are used here.
Fonts: Bungee and Barlow (SIL OFL). Libraries: three.js (MIT) and Rapier 0.19.3 (Apache-2.0, in `web/lib`).

## Run it

`web/` is a static site without a build step. Serve that folder over HTTP (opening the file directly will not work):

```bash
npx serve web
```

three.js is loaded from jsDelivr. To host it, point GitHub Pages, Vercel or Netlify at `web/`.

## Rebuild the 3D

```bash
cd blender
python world.py --res 2048 --spp 12
python finish.py
python actors.py
```

Then compress with `node pack.mjs in.glb out.glb` and `node pack_actors.mjs in.glb out.glb` (both need `@gltf-transform/core`, `extensions`, `functions` and `meshoptimizer`).
