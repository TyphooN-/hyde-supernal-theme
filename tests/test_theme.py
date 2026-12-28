"""Check the HyDE package against Supernal's original visual roles and credits."""

import hashlib
import json
from pathlib import Path
import re
import tarfile
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
THEME = ROOT / 'Configs/.config/hyde/themes/Supernal'
PALETTE = tomllib.loads((ROOT / 'colors.toml').read_text())


class Supernal(unittest.TestCase):
    def test_hyprland(self):
        data = (THEME / 'hypr.theme').read_text()
        self.assertIn('$GTK_THEME = Supernal', data)
        self.assertIn('$COLOR_SCHEME = prefer-dark', data)
        self.assertNotRegex(data, r'(?m)^\s*(exec|source|layout|gaps|rounding|opacity)')
        a, b, angle = PALETTE['hyprland_active_border'].split()
        gradient = f'rgba({a[1:]}ff) rgba({b[1:]}ff) {angle}'
        muted = 'rgba(' + PALETTE['hyprland_inactive_border'][1:] + 'ff)'
        for setting in ['active_border', 'border_active', 'border_locked_active']:
            self.assertIn(f'col.{setting} = {gradient}\n', data)
            self.assertIn(f'col.{setting.replace("active", "inactive")} = {muted}\n', data)

    def test_terminal(self):
        lines = (THEME / 'kitty.theme').read_text().splitlines()
        self.assertEqual(lines[0], '$HOME/.config/kitty/theme.conf')
        settings = dict(line.split() for line in lines[1:] if line)
        hues = 'red green yellow blue magenta cyan'.split()
        keys = ['background', *hues, 'foreground', 'muted',
                *(f'bright_{h}' for h in hues), 'bright_foreground']
        for i, key in enumerate(keys):
            self.assertEqual(settings[f'color{i}'], PALETTE[key])
        self.assertEqual(settings['selection_background'], PALETTE['selection'])
        self.assertEqual(settings['cursor'], PALETTE['bright_foreground'])

    def test_code(self):
        target, data = (THEME / 'code.theme').read_text().split('\n', 1)
        self.assertEqual(target, '${cacheDir}/wallbash/code.json')
        theme = json.loads(data)
        colors = theme['colors']
        kitty = dict(line.split() for line in (THEME / 'kitty.theme').read_text().splitlines()[1:] if line)
        for index, hue in enumerate('Black Red Green Yellow Blue Magenta Cyan White'.split()):
            self.assertEqual(colors['terminal.ansi' + hue], kitty[f'color{index}'])
            self.assertEqual(colors['terminal.ansiBright' + hue], kitty[f'color{index + 8}'])
        for surface in ['editor', 'terminal']:
            self.assertEqual(colors[surface + '.background'], PALETTE['background'])
            self.assertEqual(colors[surface + '.selectionBackground'], PALETTE['selection'] + '60')
        self.assertEqual(theme['semanticTokenColors']['function'], PALETTE['blue'])
        self.assertEqual(theme['semanticTokenColors']['string'], PALETTE['green'])
        self.assertTrue(theme['tokenColors'])

    def test_bar_and_launcher(self):
        bar = (THEME / 'waybar.theme').read_text()
        launcher = (THEME / 'rofi.theme').read_text()
        self.assertIn('@define-color main-bg #000000;', bar)
        self.assertIn('@define-color main-fg #fffdf4;', bar)
        self.assertIn('#workspaces button.urgent', bar)
        self.assertIn(PALETTE['red'], bar)
        self.assertIn('select-fg: ' + PALETTE['accent'] + 'ff;', launcher)
        self.assertIn('select-bg: ' + PALETTE['foreground'] + '14;', launcher)

    def test_static_wallbash(self):
        # This file is sourced as shell input. Permit data assignments only.
        data = {}
        for line in (THEME / 'theme.dcol').read_text().splitlines():
            if not line:
                continue
            match = re.fullmatch(r'dcol_(\w+)="(dark|[\da-fA-F]{6}|rgba\(\d+,\d+,\d+,\\1\))"', line)
            self.assertIsNotNone(match, line)
            key, value = match.groups()
            self.assertNotIn(key, data)
            data[key] = value
        self.assertEqual(data['mode'], 'dark')
        self.assertEqual(data['4xa8'], PALETTE['accent'][1:])  # Kvantum highlight
        self.assertEqual(len(data), 3 + 4 * 11 * 2)
        for n in range(1, 5):
            for key in [f'pry{n}', f'txt{n}', *(f'{n}xa{i}' for i in range(1, 10))]:
                rgb = ','.join(map(str, bytes.fromhex(data[key])))
                self.assertEqual(data[key + '_rgba'], f'rgba({rgb},\\1)')

    def test_gtk(self):
        entries = ['Supernal/index.theme']
        for v in ('3.0', '4.0'):
            entries.extend([f'Supernal/gtk-{v}/gtk.css', f'Supernal/gtk-{v}/gtk-dark.css'])
        with tarfile.open(ROOT / 'Source/Gtk_Supernal.tar.gz') as tar:
            self.assertCountEqual(tar.getnames(), entries)
            for member in tar:
                self.assertTrue(member.isfile())
                self.assertEqual(member.mode, 0o644)
                if member.name.endswith('/gtk.css'):
                    css = tar.extractfile(member).read().decode()
                    for role in ['background', 'foreground', 'selection', 'accent', 'red']:
                        self.assertIn(PALETTE[role], css)

    def test_art_and_credits(self):
        wallpapers = sorted((THEME / 'wallpapers').iterdir())
        self.assertEqual(len(wallpapers), 20)
        # Hash names and files together so a renamed or recompressed image is visible.
        manifest = hashlib.sha256()
        for path in wallpapers:
            self.assertFalse(path.is_symlink())
            manifest.update(path.name.encode() + b'\0' + hashlib.sha256(path.read_bytes()).digest())
        self.assertEqual(manifest.hexdigest(), 'd43973021a54d143fb8be9ce812414d9009fb4d5d659a08b11db02322825b51f')
        text = (ROOT / 'README.md').read_text()
        self.assertEqual(len(set(re.findall(r'https://x.com/supernalmystic/status/\d+', text))), 7)
        self.assertIn('https://x.com/eternalucis', text)
        for path in wallpapers:
            self.assertEqual(text.count(f']({path.relative_to(ROOT)})'), 1)


if __name__ == '__main__':
    unittest.main()
