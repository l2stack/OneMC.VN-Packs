# Tools (part `Tools`): shard skins for the special tools

3D item models for the OneCore tool modules. Items select them with `custom_model_data` (float 0), so a client without the pack
still shows the vanilla item.

| custom_model_data | Base item | Tool (module) |
|---|---|---|
| 7301 | netherite_pickaxe | Shard Pickaxe 3x3 (Pickaxe3X3) |
| 7302 | netherite_axe | Shard Axe (ChopAxe) |
| 7303 | netherite_axe | Shard SellAxe (SellMulti) |
| 7304 | netherite_shovel | Shard Shovel (NukeShovel) |
| 7305 / 7306 / 7307 | bucket | Shard Bucket empty / water / lava (StackBucket) |

- Java 1.21.4+: `assets/minecraft/items/<base>.json` (`range_dispatch` on `custom_model_data`, fallback = vanilla model).
- Older Java: `assets/minecraft/models/item/<base>.json` with `overrides` (these replace the vanilla model files of the four base items).
- Crystals use an animated 8-frame strip (`*_crystal.png` + `.mcmeta`). Fragments sit at their rest pose.
- The fragment bob/spin shader is NOT shipped: `source/shard-tools/shader-UNTESTED/` was never run in a client and patches `core/item`.
- Source and generator: `source/shard-tools/` (`python3 gen_toolskins.py`, Pillow only). Crystal colour is `&5` purple.

## Held transforms (v1.5.1)
Tool models are upright, so held Z rotation = vanilla handheld Z - 45 (3rd person +10, 1st person -20; mirrored for left hand), scale ~0.68/0.54, translation solved so the grip lands on the vanilla grip. Buckets use vanilla bucket values. Computed analytically, not verified in a client. `gen_toolskins.py` display values are stale.

v1.5.2: z-thickness x1.6, gui scale up, chopaxe head flipped (Y+180 in held transforms). Floating-fragment animation still needs the untested shader (not shipped).
