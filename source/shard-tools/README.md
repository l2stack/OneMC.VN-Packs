# OneMC.VN shard tool skins, revision 4

Run `python3 source/shard-tools/gen_toolskins.py` from the repository root with Pillow
installed. The generator uses Noto Sans or DejaVu Sans if present and falls
back to Pillow’s bundled font.

Open the [contact sheet](preview/contact_sheet.png) for three rest-pose views
and both icon sizes. Each GIF is a 24-frame, 3.6-second turntable that starts
in a three-quarter view. The fragments move and the animated atlas completes
three cycles per turn. The software renderer uses face shading and alpha
compositing. The static inventory panel uses the model’s GUI rotation and
fits the result to the panel.

| Skin | Base item | Head or body | Animated preview |
| --- | --- | --- | --- |
| `pickaxe3x3` | `minecraft:netherite_pickaxe` | Arched double-ended pick with gem tips and a central socket | [GIF](preview/pickaxe3x3.gif) |
| `chopaxe` | `minecraft:netherite_axe` | Broad single blade with a stepped curved edge and crystals along its spine | [GIF](preview/chopaxe.gif) |
| `sellaxe` | `minecraft:netherite_axe` | Double-bitted axe with a gold coin emblem for the item-selling tool | [GIF](preview/sellaxe.gif) |
| `nukeshovel` | `minecraft:netherite_shovel` | 6 × 8 stepped spade with a tapered tip, raised center rib, and a scooped rim over 2 units deep through the middle | [GIF](preview/nukeshovel.gif) |
| `stackbucket_empty` | `minecraft:bucket` | Hollow bucket with three purple shards on a dark floor | [GIF](preview/stackbucket_empty.gif) |
| `stackbucket_water` | `minecraft:water_bucket` | Blue water surface with a gentle shimmer | [GIF](preview/stackbucket_water.gif) |
| `stackbucket_lava` | `minecraft:lava_bucket` | Orange-yellow lava surface with dark cracks | [GIF](preview/stackbucket_lava.gif) |

The single `PALETTE` block controls all materials and preview accents. Dark
steel and gold trim frame a crystal ramp from very dark violet (`#230C31`)
through deep purple (`#5B187F`) and the server's Minecraft `&5` Shard color
(`#AA00AA`) to pale lavender (`#F9E8FF`). All three buckets share the same
tapered octagonal body, gold rim, wire handle, and purple accents.
Each kit contains a vanilla cuboid model, an item definition, a static 64 × 64
body atlas, a separate 64 × 512 crystal strip with eight 64 × 64 frames, and
32 × 32 and 16 × 16 flat icons. The strip advances every three ticks. All
models use 64 × 64 UV coordinates per frame. The last three elements of each
model are the individually rotated floating cubes in their rest pose. Only
those faces carry a tint index. The icons use the attached crystal accents.
The shovel has a long, gold-banded handle and a short socket. Small gems
accent the socket and four points along the blade rim. In the inventory
preview and flat icons, the blade points upper right and the handle extends
lower left.

## Resource pack placement

Merge each kit’s `items/`, `models/`, and `textures/` into
`assets/minecraft/`. On Java 1.21.4 and later, set the stack’s
`minecraft:item_model` component to `minecraft:<tool>`. The base item
definitions use white constant tints, allowing the crystal texture to show at
rest. The kits run on their own with the base models and animated textures.
The water texture uses partial alpha in the software previews. In-game
translucency depends on the client's item render layer. The models and
textures also support older Java resource-pack layouts
that use numeric custom model data. Add a free `custom_model_data` predicate
to the appropriate base model’s `overrides` array, point it to
`minecraft:item/<tool>`, and set the matching value on the stack.

For a flat icon, point a separate `minecraft:item/generated` model’s
`textures.layer0` at `minecraft:item/<tool>_icon` or
`minecraft:item/<tool>_icon_16`.

## Archived experimental fragment shader

The archived shader files are carried over from revision 3. The revision 4
generator only writes to `out/` and `preview/`.

**UNTESTED in a Minecraft client.** The archived overlay targets
**Java 26.3, resource pack format 97.1**. Copy
[`shards_26_3/`](shader/shards_26_3/) to the pack root and append
[`overlay_entry.json`](shader/overlay_entry.json) to the
`pack.mcmeta` overlay entries. This follows OneMC’s `shine_26_3` layout.
The vertex shader patches `minecraft:core/item` via
`assets/minecraft/shaders/core/item.vsh`, including the item cutout rendertype
used by these opaque sprites. The vanilla item fragment shader and OneMC’s
text shader remain independent. Earlier Java versions, including the
`shine_1_21_6` overlay range, use the base rest pose and the animated atlas.

The overlay item definitions encode each floating cube’s rest offset from the
tool axis in its constant tint. The shader decodes that vertex color,
restores white for texture sampling, and moves only the marked vertices.
`GameTime` from `minecraft:globals.glsl` drives a 24-tick loop with vertical
bobbing, angular motion around the tool’s Y axis, and outward drift followed
by a return. The GIF renderer uses the same radial, angular and bob formulas
in model space, sampling the matching texture frames from the PNG strip.

Java 26.3 submits item vertices after applying the item pose on the CPU.
The overlay uses the authored GUI orientation and nominal 16-pixel item slot
for the orthographic path. In perspective views it applies bounded
displacement in the submitted coordinate system, so the apparent axis can
differ from the tool axis when held or displayed in-world. GUI scale can also
affect apparent travel. Actual vertex colors, shader loading and motion
across client render contexts still need a client check.

The generator validates the emitted model JSON, the rotation and coordinate
bounds, the texel-aligned UV tile references, the detached element group, and
the element count against the 90-element cap. The GLSL source was checked
offline with the Java 26.3 includes for the plain, glint, special glint, and
OIT alpha-only vertex variants.
