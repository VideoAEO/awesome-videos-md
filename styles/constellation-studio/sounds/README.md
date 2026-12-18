# Sounds for Constellation Studio

All public domain (CC0): free to use in any video, no credit needed. Picked by description and by level against the inspiration's own loudness, not by ear. None of them is used by another style in this repo.

In the inspiration the effects are quiet: none is louder than the voice, and they mark only a graphic arriving or a scene change. `../kit/mix.py` sets every level below.

| File | Where it lands | Level in the mix | Source |
|---|---|---|---|
| `sweep.ogg` | The cut from the face to a graphic stage, the sphere sliding off, the hook title arriving | peak about 18 dB under the voice's peak | `phaserDown2` from [63 Digital sound effects](https://opengameart.org/content/63-digital-sound-effects-lasers-phasers-space-etc) by Kenney, CC0 |
| `orb.ogg` | The sphere appearing or lighting up, the chapter card's sphere rising | about 18 dB under | `phaseJump2` from [63 Digital sound effects](https://opengameart.org/content/63-digital-sound-effects-lasers-phasers-space-etc) by Kenney, CC0 |
| `pop.ogg` | A chip, card or list row settling, on the frame it stops | about 20 dB under | `pepSound3` from [63 Digital sound effects](https://opengameart.org/content/63-digital-sound-effects-lasers-phasers-space-etc) by Kenney, CC0 |
| `tick.ogg` | A block of grid squares lighting, a recap row filling (one per row or block) | about 24 dB under | `click3` from [51 UI sound effects](https://opengameart.org/content/51-ui-sound-effects-buttons-switches-and-clicks) by Kenney, CC0 |
| `music.ogg` | The music bed, a slow dark synth pad, under the whole video | about 18 LU under the voice (-34 LUFS against a -16 LUFS voice), 5 dB up in gaps | "Calm Ambient 2 (Synthwave 15k)" by cynicmusic on [OpenGameArt](https://opengameart.org/content/calm-ambient-2-synthwave-15k), first 90 s with a 3 s fade at the end, CC0. `mix.py` loops it for longer videos |

Final mix: -14 LUFS integrated, true peak -1.5 dB.
