# Tools (part `Tools`): shard skins for the special tools

32x32 2D item sprites for the OneCore tool modules. Items select them with `custom_model_data` (float 0), so a client without the pack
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
- Tool models use `item/handheld`, buckets `item/generated`, so held poses are exactly vanilla. Static textures, no shader.
- Source: `source/shard-tools/gen_toolskins.py` (Pillow only). Preview: `source/shard-tools/preview.png`.
