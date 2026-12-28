# Supernal for HyDE

Supernal is a dark [HyDE](https://hydeproject.pages.dev/) theme built around
**20 wallpapers** by [@supernalmystic](https://x.com/supernalmystic), including a
set with [@eternalucis](https://x.com/eternalucis). The colours come from the
artwork: warm ivory on pure black, deep forest greens and a focused window
border that fades from ember to mauve.

This port uses the same [palette](colors.toml) and original JPEGs as
[Supernal for Omarchy](https://github.com/TyphooN-/omarchy-supernal-theme).
Choose any wallpaper without changing the colours in your terminal.

[![Kitty showing Supernal’s regular and bright ANSI colours beside a luminous tree by @supernalmystic](preview.png)](preview.png)

*The [full-size preview](preview.png) shows Kitty using the installed HyDE theme
on a headless Sway display. The colour chart is terminal output, not a widget
or a replacement desktop layout.*

## Install

Run these commands as your normal user in an existing HyDE session with
`hydectl`. You don't need Omarchy, a build step or a separate install script.
Use the name **Supernal** exactly as shown. Back up any local edits to
`~/.config/hyde/themes/Supernal/` before importing it again.

```sh
hydectl theme import --name Supernal --url https://github.com/TyphooN-/hyde-supernal-theme
hydectl theme set Supernal
```

**Press Super + Shift + R and choose `theme`** in the Wallbash menu. This
keeps the original palette. The `auto`, `dark` and `light` modes derive
colours from the current wallpaper instead, even if Supernal is selected.

## Choose a wallpaper

| Default HyDE shortcut | Action |
| --- | --- |
| **Super + Shift + W** | Pick a global wallpaper. |
| **Super + Alt + Left / Right** | Move to the previous or next global wallpaper. |
| **Super + Shift + T** | Open the theme picker and switch back to **Supernal**. |

To use the tree from the preview on all monitors, run this after switching
to Supernal:

```sh
hyde-shell wallpaper.sh -s "$HOME/.config/hyde/themes/Supernal/wallpapers/HV01fe3WMAAb6XX.jpg" --global
```

## What the theme changes

| Component | Colours in `theme` mode |
| --- | --- |
| Hyprland | Active windows and groups use a 45° gradient from `#d84a3a` to `#c5a4c0`. Inactive borders are `#354036`. |
| Kitty | All 16 ANSI colours, the ivory cursor, dark mauve selection, tab colours and bright cyan links. |
| Waybar | Ivory on black, ember for the active workspace, dark mauve on hover and crimson for urgent workspaces and critical temperature or battery states. |
| Rofi | A 95% opaque black background with ember text over a faint ivory highlight on the selected row. |
| GTK 3 and 4 | Black windows, forest-green controls and ember accents over GTK’s built-in dark styles. Some apps supply their own styles. |
| VS Code | Editor colours, syntax highlighting and the same 16 terminal colours as Kitty when using HyDE’s [Wallbash extension](https://github.com/HyDE-Project/code-wallbash) in theme mode. The extension is not bundled. |
| Other HyDE integrations | [theme.dcol](Configs/.config/hyde/themes/Supernal/theme.dcol) supplies 44 fixed colour roles for HyDE’s templates, including those for SwayNC and Kvantum. |

Supernal doesn't ship custom icons, cursors, fonts or startup hooks. Your
HyDE layout, bar style and app settings determine how the colours appear.

## Palette

The artwork's blue-violet highlights are split between periwinkle `blue` and
lavender `magenta`. The bright green and cyan are more saturated than their
regular counterparts to pick up the highlights in the ultrawide set.

| ANSI slots | Colour | Regular | Bright |
| --- | --- | --- | --- |
| 0 / 8 | Black / muted | `#000000` | `#829080` |
| 1 / 9 | Red | `#DC143C` | `#ff8a76` |
| 2 / 10 | Green | `#bcd58b` | `#9df9ab` |
| 3 / 11 | Yellow | `#f0cf8a` | `#ffe2a4` |
| 4 / 12 | Blue | `#98a8e8` | `#b6c4f0` |
| 5 / 13 | Magenta | `#cba0e5` | `#e2c6ef` |
| 6 / 14 | Cyan | `#b7dbda` | `#a5edff` |
| 7 / 15 | Foreground | `#fffdf4` | `#fffef6` |

| Other roles | Values, in order |
| --- | --- |
| `accent`, `selection` | `#d84a3a`, `#4a3339` |
| `darker_background`, `dark_background`, `lighter_background` | `#090e0a`, `#0f150f`, `#263829` |
| `dark_foreground`, `light_foreground` | `#a3b1a3`, `#f2eedd` |
| `orange`, `brown` | `#f2a878`, `#c39a7a` |

**Contrast:** On opaque black, ivory text measures **20.61:1** and the ember
accent **4.96:1**. Crimson measures **4.21:1**, below the WCAG AA threshold
of 4.5:1 for normal text. These are colour-pair measurements, not a guarantee
of contrast over a translucent terminal or on every surface.

## Wallpapers and artist credits

**Artwork:** [@supernalmystic](https://x.com/supernalmystic), with
[@eternalucis](https://x.com/eternalucis) on *Surreal Cyborg Virtual Dimensions*.
**Theme and palette:** [TyphooN- (@MarketW1zardry)](https://x.com/MarketW1zardry).

The [20 JPEGs](Configs/.config/hyde/themes/Supernal/wallpapers/) retain their source filenames. Sixteen are
2944 × 1648 and four are 3376 × 1440. The links below open the original
posts on X and the individual images in this repository, in post order.

| Source post | Wallpapers |
| --- | --- |
| [Heavy Metal Mecha Babes](https://x.com/supernalmystic/status/2125355583541047391) · ultrawide | [1](Configs/.config/hyde/themes/Supernal/wallpapers/HX7HW5-XkAEEvSb.jpg) · [2](Configs/.config/hyde/themes/Supernal/wallpapers/HX7HXSwWAAEDFQj.jpg) · [3](Configs/.config/hyde/themes/Supernal/wallpapers/HX7HX4IXMAAT3Ac.jpg) · [4](Configs/.config/hyde/themes/Supernal/wallpapers/HX7HYbXXAAAaJCd.jpg) |
| [Mecha Musume](https://x.com/supernalmystic/status/2120998040312135964) | [1](Configs/.config/hyde/themes/Supernal/wallpapers/HW9MVnVXYAEek3i.jpg) · [2](Configs/.config/hyde/themes/Supernal/wallpapers/HW9MWNiXsAA1xNi.jpg) |
| [Surreal Cyborg Virtual Dimensions](https://x.com/supernalmystic/status/2117272712410198362) · with @eternalucis | [1](Configs/.config/hyde/themes/Supernal/wallpapers/HWIPz94WkAE_I9k.jpg) · [2](Configs/.config/hyde/themes/Supernal/wallpapers/HWIP6pMWIAEu-p7.jpg) · [3](Configs/.config/hyde/themes/Supernal/wallpapers/HWIQORIXoAEYvya.jpg) · [4](Configs/.config/hyde/themes/Supernal/wallpapers/HWIQQAXXgAAmRf3.jpg) |
| [Acid Mecha Knights](https://x.com/supernalmystic/status/2116335721170554992) | [1](Configs/.config/hyde/themes/Supernal/wallpapers/HV66ckTWIAASzON.jpg) · [2](Configs/.config/hyde/themes/Supernal/wallpapers/HV66g0BXQAALFyG.jpg) · [3](Configs/.config/hyde/themes/Supernal/wallpapers/HV66xhnWYAAmC-Y.jpg) · [4](Configs/.config/hyde/themes/Supernal/wallpapers/HV68EhvWgAApYIQ.jpg) |
| [Local AI is the future](https://x.com/supernalmystic/status/2115906238118555695) | [Tree](Configs/.config/hyde/themes/Supernal/wallpapers/HV01fe3WMAAb6XX.jpg) |
| [Bio Acid Mecha](https://x.com/supernalmystic/status/2115549467394912416) | [1](Configs/.config/hyde/themes/Supernal/wallpapers/HVvwaekW4AEoQdL.jpg) · [2](Configs/.config/hyde/themes/Supernal/wallpapers/HVvwyN5XAAEH5xr.jpg) · [3](Configs/.config/hyde/themes/Supernal/wallpapers/HVvwzwgXIAAd8_E.jpg) · [4](Configs/.config/hyde/themes/Supernal/wallpapers/HVvw0XqWIAAaGVr.jpg) |
| [Shout out to @neet5tar](https://x.com/supernalmystic/status/2112532046216134680) | [Portrait](Configs/.config/hyde/themes/Supernal/wallpapers/HVE4oTOX0AAtg9d.jpg) |

## Compatibility and verification

This package uses [HyDE’s native theme layout](Configs/.config/hyde/themes/Supernal/),
not a standalone Hyprland config. The [GTK archive](Source/Gtk_Supernal.tar.gz)
contains only theme metadata and CSS. HyDE imports the generated files directly.

Tested with [HyDE `cc82455`](https://github.com/HyDE-Project/HyDE/commit/cc824554ac63417d58253ea6764dc0045d963dce)
in an isolated Wayland session. The checks covered importing all 20 images,
switching wallpapers and switching to another theme and back. Hyprland’s
config checker accepted the generated borders. The preview shows the terminal
on Sway, not a full Hyprland session.

To check a checkout without applying anything to your desktop, run these
commands from the repository root with Python 3.11 or newer:

```sh
python3 -B tools/build.py --check
python3 -B -m unittest discover -s tests
```

After editing [colors.toml](colors.toml) or the [GTK styles](tools/gtk.css.in),
run `python3 tools/build.py` to regenerate the package. For the colour sampling
method and contrast measurements, see the [original palette assessment](https://github.com/TyphooN-/omarchy-supernal-theme/blob/d5e984ecac43f9ec3b20517fc14e8f9e3c30df54/docs/palette-assessment.md).

## License

The theme configuration, build tools and tests are licensed under
[GPL-3.0-or-later](LICENSE). The wallpapers are included with permission
from the credited artists. The software licence does not extend to their
artwork. Contact the artists about other uses.
