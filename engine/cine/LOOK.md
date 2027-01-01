# The cinematic look: 8 points for every video (owner's standing rule, 1 Jan 2027)
Sushil's words, in short: saying "cinematic" or "HyperFrames" is not enough; these eight things must be in the picture without him asking,
in every video we make: long film, short, reel, trailer, ad, for every channel. Go through them **while designing each scene**, not at the end.

| # | Point | What it means | 3D (`engine/cine/cine.py`) | Code animation (HyperFrames, canvas, SVG) |
|---|---|---|---|---|
| 1 | High-poly geometry | Real detail. Nothing perfectly sharp, straight or equal | `block()`, `course()`, bevels, small random turn and size; CC0 models with `app()` | Detailed shapes: 3 or more tones per object, rim highlight, contact shadow, small irregularities. No plain boxes or clip-art icons |
| 2 | PBR textures | Stone looks like stone, metal like metal | `pbr('castle_wall_slates',1.1)`: scanned colour, roughness and relief | Real texture images (wood, paper, stone, metal) in the shapes, blend multiply/overlay, with a light gradient on top |
| 3 | HDRI sky light | The sky lights the scene: night, dawn, noon, overcast | `night()` or `world('kloppenheim_06_puresky')` | One light direction and one sky colour per scene; every object takes that tint and throws its shadow the same way |
| 4 | Practical lights | Lamps, windows, diyas, headlights that are seen **and** light what is near | `practical(loc,w)` | Radial glow plus a warm patch on the objects beside the lamp, slight flicker |
| 5 | Reflections | Wet stone, water, polished metal mirror the lights | `wet(material,amount)` | Flipped, faded copy of the scene under the ground line, broken by ripples; moving shine on metal |
| 6 | Volumetric steam, mist, smoke | Air that catches light | `steam()`, `mist()` | 2 or 3 soft cloud layers (ready-made PNG, radial gradients) at different speeds, brighter near a lamp; light rays |
| 7 | Particles | Rain, snow, dust, sparks, petals, with depth | `rain(rgb,depth,t)`, `snow=True` | Three layers: far small and slow, near big, fast and blurred; some pass **behind** objects |
| 8 | Bloom and colour grade | Lights bloom softly, warm against cool, one grade for the whole film | `finish()` | Additive glow on lights, cool shadows with warm highlights, vignette, fine grain |

## Use them with sense
* **Truth first.** Rain, snow, fog, night and crowds change what a viewer believes. In a weather, road or "right now" scene show only what the
  sources say; where the picture is only a mood, write सांकेतिक. Noon scenes keep points 1, 2, 3, 8 and dust or pollen; do not force rain or lamps on them.
* **Text stays clean.** Captions, numbers and maps sit on a calm dark or blurred area; bloom and rain are never drawn over them.
* **Real photos stay real.** On photos of places only 7 (light dust), 8 and a slow depth move. Never paint in lights, snow or people.
* **Never the same scene twice.** The kit is a set of tools, not a template: a new place, palette, hour and camera each time.
* No country or state borders, no real person, no other creator's scene (the reel Sushil sent showed a tea stall with a scooter: do not copy it).
* The idea still comes first: hook, a fact worth sharing, and motion that explains it. A beautiful frame with nothing to say is skipped.

## Which route
* **Long film or short with a place, a building or a story:** 3D hero scenes with this kit (a 1080×1920 frame takes about 5 to 8 min on 2 cores,
  so render key frames and move the camera between them by depth, or move only rain, steam and light over one frame).
* **Daily reel:** HyperFrames as before, with the right-hand column in every scene. When the topic has a building, street, train or landscape, render
  **one 3D hero frame** with the kit for the hook or the cover and animate rain, smoke, light and captions over it. If bpy or Poly Haven cannot
  be reached, do not lose the slot: use the right-hand column only and say so in the log.
* **Illustrated channel (Kisan Academy):** keep the drawn style; points 1, 3, 6, 7, 8 and soft light make it rich.

## Setup and sample
`pip install bpy==5.3.1 openexr opencv-python-headless --break-system-packages` (Python 3.13). Textures, skies and models come from Poly Haven (CC0, no credit
needed) into `~/.cache/cine_assets`. Names: `https://api.polyhaven.com/assets?t=textures|hdris|models`.
`python3 engine/cine/demo.py /tmp/a.jpg` and the same with `flat` show one scene with and without the 8 points; `Q=.45 SPP=16` makes a quick preview.

## Gate before publishing
Look at the contact sheet and answer for every scene: which of the 8 are in it, and if one is missing, is that because it does not belong there?
A scene with flat colours, no light source, no depth or no grade is redone. Write one line in the log: `look: 1,2,3,4,8 (no rain: daytime)`.
