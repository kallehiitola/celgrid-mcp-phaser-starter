# Cryptbound Phaser 3 Starter - Agent Instructions

This game uses **Celgrid MCP (`celgrid-mcp`)** for all pixel art sprites and animations.

## Art & Engine Rules
- Palette lock: `apollo` (Dungeon Apollo, 16 colors).
- Character and prop grid size: `24x24` pixels, `side` view, `dark` outline. VFX grid size: `16x16`.
- Always call `celgrid_guide` first if starting a fresh session.
- Generate base poses at `frames: 1, quality: "studio"`, then animate with `source_asset` + `source_frame: 1`.
- After downloading `pack.zip`, copy `sprite.png` and `atlas.json` into `public/assets/` and load with `pixelArt: true` (integer zoom only).
- Never drop blurry 1024px diffusion PNGs into `public/assets/`.
