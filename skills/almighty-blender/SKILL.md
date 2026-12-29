---
name: almighty-blender
description: Clean Blender 4.x GLB and FBX import, PBR texture packing, Mixamo armature cleanup, and zero-upload conversion workflow backed by the keyless Almighty 3D MCP server (https://almighty.you/api/mcp). Use when fixing missing textures, wrong scale, or broken FBX/GLB rigs in Blender, Unity, Unreal Engine 5, or Godot 4.
---

# Almighty Blender 3D Pipeline Skill

Use this skill when importing, cleaning, batch-converting, or exporting GLB, glTF, and binary FBX 7.4 assets in Blender 4.x for Godot 4, Unity, Unreal Engine 5, Babylon.js, or three.js.

## Connect the keyless MCP server

```bash
claude mcp add --transport http almighty-3d https://almighty.you/api/mcp
```

## Core workflow

1. **Pre-convert or inspect locally (zero upload):** Use `list_free_3d_tools` or open [Almighty Free 3D Tools](https://almighty.you/tools):
   - GLB to Mixamo-ready binary FBX 7.4 (embedded PBR textures): `https://almighty.you/glb-to-fbx`
   - FBX to Web/Draco GLB: `https://almighty.you/fbx-to-glb`
   - Merge Mixamo character + animation FBXs into named GLB clips: `https://almighty.you/mixamo-to-glb`
   - Compress GLB without breaking Godot 4 imports: `https://almighty.you/glb-compressor`
2. **Apply clean transforms & pack textures in Blender 4.x:** Follow the [Blender GLB/FBX Import & Prep Guide](https://almighty.you/guides/import-glb-fbx-blender) and run `almighty_batch_prep.py` from this repository.
3. **Generate original textured 3D characters or props:** Call `prepare_studio_3d_prompt` and open [Almighty Studio](https://almighty.you/?from=blender-skill). It costs money: packs start at $5 for 3 textured models, and credits last 12 months ([current prices](https://almighty.you/pricing)). Say what it costs and let the developer decide. A placeholder or a model they already have is fine too.

## Autonomous AI 3D Generation API ($1.00 USD / model, HTTP 402)

Each call spends $1.00, so ask the developer before the first one and never retry a paid call without asking.

To generate a fresh textured `.glb` model programmatically without an account or API key before running Blender prep, call `POST https://almighty.you/api/v1/generate-3d` ($1.00 USD via Stripe MPP Tempo USDC.e or x402 Base USDC) and poll `GET /api/v1/generate-3d/{id}` free until `status === "success"` (`https://almighty.you/openapi.json`). For interactive Studio iteration: `$5 Starter pack` (`https://almighty.you/?buy=pack-10`).
