# Almighty 3D Blender 4.x Workflow (Add-on + Headless Batch Script)

Drop-in MIT-licensed Blender 4.x add-on and headless CLI pipeline for preparing textured **GLB** and **FBX** assets generated in [Almighty 3D Studio](https://almighty.you/?from=blender) or converted with the zero-upload browser tools at [almighty.you/tools](https://almighty.you/tools?utm_source=github-blender&utm_medium=readme).

## What It Does

1. **One-click floor pivot & meter scaling (`almighty_3d_prep.py`)**: Centers X/Y bounds, snaps the lowest vertex to `Z = 0`, scales to your target meter height (default `1.8m`), applies transforms, and packs all PBR textures.
2. **Engine-specific export presets**:
   - **Godot 4 & Three.js**: Binary `.glb` with embedded PBR textures and Y-up.
   - **Unity**: Binary FBX 7.4 with `path_mode="COPY"`, `embed_textures=True`, and applied scale.
   - **Unreal Engine 5**: Binary FBX 7.4 with face smoothing groups and embedded textures.
3. **Headless CLI batch prep (`scripts/batch_prep.py`)**: Normalize an entire folder of GLB/FBX assets in CI or before importing into your game engine.

## Install the Blender 4.x Add-on

1. Download `almighty_3d_prep.py` from this repository.
2. In Blender 4.x, open **Edit > Preferences > Add-ons > Install from Disk** and select `almighty_3d_prep.py`.
3. Enable **Import-Export: Almighty 3D Asset Prep (GLB/FBX Pipeline)**.
4. Open the 3D Viewport sidebar (`N`) -> **Almighty 3D** tab.

## Run Headless Batch Prep

```bash
blender --background --python scripts/batch_prep.py -- ./input_glb ./output_fbx --engine unity --height 1.8
```

Supported `--engine` targets: `godot`, `threejs`, `unity`, `unreal`.

## Generate Game-Ready 3D Assets or Convert in Browser

- **Generate textured 3D models (GLB, Draco GLB, Mixamo-ready FBX & STL):**
  - [Photo to 3D Model ($2 see-it-first, no signup, exports GLB/FBX/OBJ/.blend/STL)](https://almighty.you/photo-to-3d-model?utm_source=github&utm_medium=readme&utm_campaign=almighty_blender_workflow)
  - [Starter Pack: 3 textured 3D models for $5 one-time](https://almighty.you/?buy=pack-10)
  - [Maker Pack: 10 textured 3D models for $15 one-time](https://almighty.you/?buy=pack-30)
- **Zero-upload browser converters:** [GLB to FBX](https://almighty.you/glb-to-fbx) | [FBX to GLB](https://almighty.you/fbx-to-glb) | [GLB Compressor](https://almighty.you/glb-compressor) | [GLB Viewer](https://almighty.you/glb-viewer)
- **Connect your AI coding agent (Claude Code, Cursor, Windsurf, VS Code):**
  ```bash
  claude mcp add --transport http almighty-3d https://almighty.you/api/mcp
  ```
  Official MCP Registry: `you.almighty/3d-tools` | Docs: [almighty.you/mcp](https://almighty.you/mcp) | Repo: [founden-bot/almighty-3d-mcp](https://github.com/founden-bot/almighty-3d-mcp)

## Companion Engine Starter Repos (MIT)

- [almighty-orbit-threejs](https://github.com/founden-bot/almighty-orbit-threejs)
- [almighty-orbit-godot](https://github.com/founden-bot/almighty-orbit-godot)
- [almighty-orbit-babylonjs](https://github.com/founden-bot/almighty-orbit-babylonjs)
- [almighty-orbit-unity](https://github.com/founden-bot/almighty-orbit-unity)
- [almighty-orbit-unreal](https://github.com/founden-bot/almighty-orbit-unreal)

## License

MIT

## Install as an AI Coding Agent Skill

Install the [almighty-blender skill on skills.sh](https://skills.sh/founden-bot/almighty-blender-workflow/almighty-blender) for Claude Code, Cursor, Codex, or Windsurf:

```bash
npx skills add founden-bot/almighty-blender-workflow
```

## Blender 4.2+ One-Click Extension Install

Download [`add-on-almighty_3d_prep-v1.0.0.zip`](https://raw.githubusercontent.com/founden-bot/almighty-blender-workflow/main/dist/add-on-almighty_3d_prep-v1.0.0.zip) and install directly in Blender 4.2+ via **Edit > Preferences > Get Extensions > Install from Disk**.

## AI Agent API & MCP Integration

- **Pay-per-call AI 3D Generation API ($1.00 USD / model, no API key):** `POST https://almighty.you/api/v1/generate-3d` via Stripe MPP (Tempo USDC.e) or x402 (Base USDC), with free polling at `GET /api/v1/generate-3d/{id}` for the downloadable binary `.glb` URL. Docs: [almighty.you/ai-3d-api](https://almighty.you/ai-3d-api) | OpenAPI 3.1: [almighty.you/openapi.json](https://almighty.you/openapi.json).
- **Keyless Remote 3D Pipeline MCP Server:** Connect Claude Code, Cursor, Windsurf, or VS Code to `https://almighty.you/api/mcp` (`you.almighty/3d-tools`) for engine import code and zero-upload browser converters.

## Free Browser PBR, HDRI & Mesh Tools (Zero Upload)

All tools below run 100% client-side in your browser with no account and no server uploads:

- [HDRI to Cubemap Skybox Converter](https://almighty.you/hdri-to-cubemap) - Convert 360 equirectangular `.hdr` and panorama images into 6 seamless cubemap faces (`px..nz`) or 4x3 cross atlases with ACES Filmic tone mapping.
- [ORM Texture Packer](https://almighty.you/orm-texture-packer) - Pack Ambient Occlusion (R), Roughness (G), and Metallic (B) channels into a single glTF / Unity / Unreal linear texture.
- [PBR Texture Previewer](https://almighty.you/pbr-texture-previewer) - Inspect Albedo, Normal, Roughness, Metallic, and AO maps on real-time 3D primitives.
- [Normal Map Generator](https://almighty.you/normal-map-generator) & [Seamless Texture Generator](https://almighty.you/seamless-texture-generator) - Create Sobel/Scharr tangent-space normal maps and tileable textures locally.
- [FBX Texture Embedder](https://almighty.you/fbx-embed-textures) & [GLB Draco Compressor](https://almighty.you/glb-compressor) - Pack loose textures inside binary FBX 7.4 or shrink GLBs by 60 to 90 percent for web and mobile.

## Workflow Comparisons
- [Browser Blender Alternative: Convert .blend/FBX/GLB/STL Without Installing Blender](https://almighty.you/blender-alternative)
- [Fusion 360 Alternative for 3D Printing: Free Browser Parametric STL & STEP Tools](https://almighty.you/fusion-360-alternative)
- [Tinkercad Alternative: Organic AI 3D Models & Parametric STL Generators](https://almighty.you/tinkercad-alternative)


## Commercial Production Workflows & Sample Assets (Almighty Studio)

Shipping 3D assets for a commercial game, WebGL client build, Shopify storefront, or CAD configurator? Every Almighty commercial checkout includes corporate Tax/VAT ID support, instant Stripe PDF invoices, and full commercial rights:

- **For Studios & Agencies**: [Monthly rollover plans ($29-$249/mo), Agency packs ($149/$399) & 48h 10-asset sprints ($299)](https://almighty.you/studios?utm_source=github&utm_medium=repo&utm_campaign=commercial_2026_12)
- **Rigged Game Characters**: [Order custom rigged & animated GLB + FBX characters from concept art ($29 each) + CC0 samples](https://almighty.you/game-characters?utm_source=github&utm_medium=repo&utm_campaign=commercial_2026_12)
- **Shopify & WebAR E-Commerce**: [Sub-4 MB Web GLB + Apple AR Quick Look USDZ pipeline & CC0 product samples](https://almighty.you/shopify-3d-models?utm_source=github&utm_medium=repo&utm_campaign=commercial_2026_12) (see also [founden-bot/almighty-shopify-ar-3d-starter](https://github.com/founden-bot/almighty-shopify-ar-3d-starter))
- **CAD & STEP to Web 3D**: [Zero-upload WebAssembly STEP/IGES to GLB, USDZ & 3MF pipeline](https://almighty.you/cad-to-web-3d?utm_source=github&utm_medium=repo&utm_campaign=commercial_2026_12)
- **Batch Folder Converter & AI Agent API**: [Unlimited batch passes](https://almighty.you/unlimited?utm_source=github&utm_medium=repo&utm_campaign=commercial_2026_12) · [Keyless MCP Server (`you.almighty/3d-tools`)](https://almighty.you/mcp?utm_source=github&utm_medium=repo&utm_campaign=commercial_2026_12) · [Pay-per-call HTTP 402 API ($1/model)](https://almighty.you/ai-3d-api?utm_source=github&utm_medium=repo&utm_campaign=commercial_2026_12)

## Look-First Native .blend, PBR Texture & Auto-Rig Tools

Generate or upgrade meshes directly for Blender 3.6 - 5.x with **preview-before-you-pay checkout** (inspect in 3D first, pay only if you keep it, no subscription, no account):

- **Text or photo straight to native `.blend` ($2):** [almighty.you/ai-blender-model-generator](https://almighty.you/ai-blender-model-generator?utm_source=github&utm_medium=readme&utm_campaign=almighty_blender_workflow)
- **Paint PBR textures (albedo, metallic, roughness, normal) onto any clay mesh ($2):** [almighty.you/ai-texture-3d-model](https://almighty.you/ai-texture-3d-model?utm_source=github&utm_medium=readme&utm_campaign=almighty_blender_workflow)
- **Auto-rig quadrupeds, creatures, or arms-down characters (free check, $2 Look-First):** [almighty.you/auto-rig-animal](https://almighty.you/auto-rig-animal?utm_source=github&utm_medium=readme&utm_campaign=almighty_blender_workflow)
- **Rigged 65-bone animated game character from concept art ($5, GLB + FBX + `.blend`):** [almighty.you/game-characters](https://almighty.you/game-characters?utm_source=github&utm_medium=readme&utm_campaign=almighty_blender_workflow)
- **Repeat-maker credit packs:** [$5 for 3 models / $15 for 10 models / $50 for 35 models](https://almighty.you/pricing?utm_source=github&utm_medium=readme&utm_campaign=almighty_blender_workflow#packs) (credits valid for 12 months).


## Q1 2027 Commercial 3D Pipelines & Asset Packs

- **Commercial 3D Asset Packs & CC0 Samples:** https://almighty.you/3d-asset-packs?utm_source=github&utm_medium=repo&utm_campaign=blender_workflow
- **ArchViz (IFC / Rhino 3DM / STEP to Web GLB & Apple USDZ):** https://almighty.you/archviz-3d-models?utm_source=github&utm_medium=repo&utm_campaign=blender_workflow
- **Studio Pro Plans ($29-$249/mo with credit rollover & Stripe Tax/VAT invoices):** https://almighty.you/studios?utm_source=github&utm_medium=repo&utm_campaign=blender_workflow
- **Live Marketplace Packs:** [itch.io Toolkit Pack](https://almighty3d.itch.io/almighty-blender-40-50-glb-mixamo-prep-add-on-rigged-character-pack-mit-cc0) | [3DExport $5 Commercial Pack](https://3dexport.com/3d-model-almighty-rigged-orc-cook-character-pbr-game-props-blender-glb-mixamo-prep-toolkit-707411)


## Gaussian Splat (`.spz`, `.ply`, `.splat`) & STEP CAD Utilities

- `splat/inspect.mjs`: Zero-dependency Node.js inspector for Niantic Scaniverse `.spz`, INRIA/SuperSplat `.ply`, and `.splat` files.
- `splat/blender_clean_splat_mesh.py`: Blender 4.2+ vertex-weld, normal-recalculation, and decimation script for converted splat meshes.
- Free zero-upload browser converters: [Gaussian Splat to Mesh](https://almighty.you/gaussian-splat-to-mesh) · [STEP to GLB](https://almighty.you/step-to-glb) · [Blend Viewer](https://almighty.you/blend-viewer)
- Commercial pipelines & Studio Pro ($29-$249/mo): [Gaussian Splat Pipeline](https://almighty.you/gaussian-splat-pipeline) · [CAD to Web 3D](https://almighty.you/cad-to-web-3d) · [For Studios](https://almighty.you/studios#studio-plans)

## Character Reference, 3D Chibi & Craft Pattern Makers (Preview First, $5)

Need orthographic reference sheets or craft-ready patterns alongside your Blender pipeline?

- [Character Turnaround Sheet (Front, Side, Back) + Rigged 3D](https://almighty.you/character-turnaround-sheet) ([日本語](https://almighty.you/ja/character-turnaround-sheet) | [한국어](https://almighty.you/ko/character-turnaround-sheet) | [繁體中文](https://almighty.you/zh-tw/character-turnaround-sheet))
- [3D Chibi Maker](https://almighty.you/chibi-maker) (rigged, blinking & lip-sync ready VRM / FBX / GLB)
- [Plush Sewing Pattern Maker](https://almighty.you/plush-pattern-maker) (open-source ARAP unfolder: [founden-bot/mesh-to-plush-pattern](https://github.com/founden-bot/mesh-to-plush-pattern))
- [Free 3D Model to Papercraft Unfolder](https://almighty.you/3d-model-to-papercraft) (0% distortion PDF + Cricut SVG) & [Photo to Papercraft Maker ($5)](https://almighty.you/papercraft-maker)
- [12-Expression Chat Sticker Pack Maker ($5)](https://almighty.you/sticker-pack-maker) (LINE 370x320, WhatsApp/Telegram 512px, Discord & A4 print)


### Related Open-Source Validators & 2027 Creator Benchmarks (MIT / CC0)
- Zero-dependency VRM 0.x/1.0, VRMA, GLB, MMD PMX & Live2D PSD (8BPS) binary validator CLIs: https://github.com/founden-bot/image-to-vrm-vrchat-mmd-guide
- EN / JA / KO Live2D + VRM + VRChat + REST/MCP API 2027 benchmark: https://founden-bot.github.io/image-to-vrm-vrchat-mmd-guide/live2d-vrm-vtuber-2027/
- Free CC0 Live2D Practice PSDs & Rigged VRM Avatars: https://almighty.you/free-live2d-psd and https://almighty.you/free-vrm-models
- REST API Docs & Remote MCP Server: https://almighty.you/docs/api and https://almighty.you/mcp

## 2027 Q1 3D-Printing STL & 3MF Validator (MIT)
- Zero-dependency binary/ASCII STL & 3MF manifold, volume & build-plate checker (`scripts/check-stl-3mf.mjs`) + EN/DE/FR/JA benchmarks: https://founden-bot.github.io/image-to-vrm-vrchat-mmd-guide/stl-3mf-3d-print-2027/
- Direct watertight STL/3MF & tabletop miniature packs: https://almighty.you/tabletop-miniature-packs · https://almighty.you/ai-stl-generator · [iOS/macOS App](https://apps.apple.com/app/id6851774203)


## 2027 Visual 2D-to-3D Demos, REST API & Remote MCP Workflows

- Visual before-and-after demos (2D -> 65-bone rigged VRM/FBX/PMX & 2D -> watertight 32mm STL/3MF) plus runnable MIT Node.js & Python API quickstarts: [English](https://founden-bot.github.io/image-to-vrm-vrchat-mmd-guide/api-workflows-2027/) · [日本語](https://founden-bot.github.io/image-to-vrm-vrchat-mmd-guide/api-workflows-2027/ja/) · [繁體中文](https://founden-bot.github.io/image-to-vrm-vrchat-mmd-guide/api-workflows-2027/zh-tw/)
- One-time 12-month Studio & API credit packs ($15 for 10 models / $50 for 35 models, no subscription): https://almighty.you/pricing#packs


## Agent Discovery, Credit Packs & Offline 3D Viewer (2027)

- **Prepaid Studio & REST API Credit Packs (No Subscription):** [almighty.you/pricing#packs](https://almighty.you/pricing#packs) ($5 for 3 models, $15 for 10 models, $50 for 35 models)
- **Free Offline iPhone, iPad & Mac 3D Viewer (GLB, FBX, VRM, PMX, STL, 3MF, STEP):** [App Store (ID 6851774203)](https://apps.apple.com/app/id6851774203)
- **Claude Code, Gemini CLI, Cursor MCP & Global A2A:** [MCP Docs Hub](https://founden-bot.github.io/almighty-3d-mcp/) | [Global A2A Registry](https://www.a2a-registry.org/agent/you.almighty.almighty_3d)

## Q1 2027 Blender, Colab & Rigged Creator Pack Links

- **Blender 4.2+ Extension ZIP (v1.1.0, SPDX GPL-3.0-or-later):** `dist/add-on-almighty_3d_prep-v1.1.0.zip` (Install via Edit > Preferences > Add-ons > Install from Disk)
- **Free Browser .blend Viewer & Converters (No Blender needed):** https://almighty.you/blend-viewer | https://almighty.you/blend-to-glb | https://almighty.you/blend-to-fbx
- **Interactive Google Colab GLB/VRM/STL Inspector & Batch Pipeline:** https://colab.research.google.com/github/founden-bot/almighty-3d-mcp/blob/main/notebooks/almighty_q1_2027_3d_pipeline.ipynb
- **Multi-Avatar 3D Creator Packs (4 for USD 15, 10 for USD 30, see #1 in 3D first):** https://almighty.you/avatar-packs
