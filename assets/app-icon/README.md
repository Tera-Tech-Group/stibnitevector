# StibniteVector app icon

Norite brand guide v3. Flat lead-gray badge, Bone glyph, no gradients.

| Colour | Hex | Used for |
|---|---|---|
| Badge | `#4B4F58` | the rounded-square field |
| Bone | `#F2EEE6` | the path glyph |
| Nightly badge | `#32363E` | the nightly field only |

**Tile:** `viewBox="0 0 1024 1024"`, corner radius 232. macOS files add Apple's transparent margin
(the tile is 824/1024 of the canvas). Windows and Linux use the tile edge to edge.

`stibnitevector.svg` is the canonical artwork from the Norite brand kit. Licence: `LICENSE.txt`
and `docs/brand/LICENSE-brand.txt`. The marks are Norite trademarks, not open source.

## Files

| File | What |
|---|---|
| `stibnitevector.svg` | master vector |
| `stibnitevector-small.svg` | the same artwork for the scalable theme icon |
| `stibnitevector-1024.png` | full tile, 1024 px |
| `stibnitevector-macos-512.png` | tile with Apple's margin, 512 px |
| `stibnitevector.icns` / `.ico` | macOS and Windows icon sets |
| `hicolor/<size>/apps/studio.norite.stibnitevector.png` | Linux theme icons, 16 to 512 px |
| `stibnitevector-nightly.*` | nightly treatment, deeper badge |

Regenerate the nightly set with `python3 packaging/nightly-icons.py`.
