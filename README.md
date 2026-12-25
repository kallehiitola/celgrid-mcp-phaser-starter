# Celgrid MCP + Phaser 3 Playable Starter (`celgrid-mcp-phaser-starter`)

A minimal, zero-mixel Phaser 3 dungeon room wired directly to **Celgrid MCP** (`celgrid-mcp`) and pre-loaded with authentic 24x24 **Cryptbound** sprites exported from [Celgrid](https://celgrid.ai).

## Play in 10 Seconds
```bash
npm run dev
# Open http://localhost:4173 (Move: A/D or Arrows, Jump: W, Attack: Space)
```

## Add New Matching Enemies or Bosses via Claude Code / Cursor
1. Register Celgrid MCP:
   ```bash
   claude mcp add celgrid -e CELGRID_API_KEY=cg_live_your_key -- npx -y github:kallehiitola/celgrid-mcp
   ```
2. Ask your coding agent:
   > "Using Celgrid MCP, generate a 24x24 side-view Cryptbound slime boss locked to the `apollo` palette with a 6-frame attack cycle, export its Phaser spritesheet into `public/assets/`, and spawn it in `CryptboundScene`."

## Why Every Pixel Stays Razor Sharp
- Every sprite is an exact 24x24 (or 16x16 VFX) indexed integer grid with zero anti-aliased alpha fringe.
- Phaser is configured with `pixelArt: true`, `antialias: false`, `roundPixels: true`, and integer `zoom: 4`.
- Includes `CLAUDE.md` and `.cursor/rules/celgrid-pixel-art.mdc` so AI coding agents preserve palette and grid consistency automatically.

## Bring Your Own Animation
Have an animation as a GIF? The free [GIF to Sprite Sheet Converter](https://celgrid.ai/tools/gif-to-sprite-sheet) turns it into an atlas and an animation file for Phaser 3 in your browser, and keeps the time of every frame. No sign-in, and your GIF is not uploaded.
