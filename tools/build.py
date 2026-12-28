"""Render Supernal's HyDE files. No dependencies or desktop access needed."""

import argparse
import gzip
import io
import json
from pathlib import Path
import re
import tarfile
import tomllib

ROOT = Path(__file__).resolve().parents[1]
THEME = ROOT / 'Configs/.config/hyde/themes/Supernal'
GTK = ROOT / 'Source/Gtk_Supernal.tar.gz'
ANSI = (
    'background', 'red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'foreground',
    'muted', 'bright_red', 'bright_green', 'bright_yellow', 'bright_blue',
    'bright_magenta', 'bright_cyan', 'bright_foreground',
)


def borders(c):
    start, end, angle = c['hyprland_active_border'].split()
    active = f'rgba({start[1:]}ff) rgba({end[1:]}ff) {angle}'
    inactive = f'rgba({c["hyprland_inactive_border"][1:]}ff)'
    return f'''$HOME/.config/hypr/themes/theme.conf
$GTK_THEME = Supernal
$COLOR_SCHEME = prefer-dark

general {{
    col.active_border = {active}
    col.inactive_border = {inactive}
}}

group {{
    col.border_active = {active}
    col.border_inactive = {inactive}
    col.border_locked_active = {active}
    col.border_locked_inactive = {inactive}
}}
'''


def kitty(c):
    settings = '''$HOME/.config/kitty/theme.conf
foreground {foreground}
background {background}
selection_foreground {bright_foreground}
selection_background {selection}
cursor {bright_foreground}
cursor_text_color {background}
dynamic_background_opacity yes

active_border_color {accent}
inactive_border_color {hyprland_inactive_border}
active_tab_background {accent}
active_tab_foreground {background}
inactive_tab_background {dark_background}
inactive_tab_foreground {dark_foreground}
url_color {bright_cyan}

'''.format_map(c)
    return settings + ''.join(f'color{i} {c[key]}\n' for i, key in enumerate(ANSI))


def code(c):
    # Wallbash's stock editor template derives multiple ANSI slots from one shade.
    # Set them explicitly so shell output matches a standalone Kitty window.
    colors = {}
    for i, hue in enumerate('Black Red Green Yellow Blue Magenta Cyan White'.split()):
        colors['terminal.ansi' + hue] = c[ANSI[i]]
        colors['terminal.ansiBright' + hue] = c[ANSI[i + 8]]

    for surface in ('editor', 'terminal', 'activityBar', 'sideBar', 'input', 'dropdown',
                    'editorWidget', 'editorSuggestWidget', 'statusBar', 'notifications',
                    'quickInput', 'menu'):
        colors[surface + '.background'] = c['background']
        colors[surface + '.foreground'] = c['foreground']
    for surface in ('editor', 'terminal'):
        colors[surface + 'Cursor.foreground'] = c['bright_foreground']
        colors[surface + 'Cursor.background'] = c['background']
        colors[surface + '.selectionBackground'] = c['selection'] + '60'
        colors[surface + '.selectionForeground'] = c['bright_foreground']
        colors[surface + '.inactiveSelectionBackground'] = c['selection'] + '30'
        colors[surface + '.findMatchBackground'] = c['yellow'] + '40'
        colors[surface + '.findMatchBorder'] = c['yellow']

    def assign(value, keys):
        colors.update(dict.fromkeys(keys.split(), value))

    assign(c['background'], 'button.foreground badge.foreground activityBarBadge.foreground '
           'tab.activeBackground tab.inactiveBackground panel.background editorGroupHeader.tabsBackground '
           'titleBar.activeBackground titleBar.inactiveBackground')
    assign(c['foreground'], 'foreground tab.activeForeground titleBar.activeForeground '
           'editorLineNumber.activeForeground list.activeSelectionForeground list.hoverForeground '
           'editorSuggestWidget.selectedForeground menu.selectionForeground')
    assign(c['muted'], 'descriptionForeground tab.inactiveForeground titleBar.inactiveForeground '
           'activityBar.inactiveForeground editorLineNumber.foreground input.placeholderForeground '
           'input.border dropdown.border editorWidget.border menu.border gitDecoration.ignoredResourceForeground')
    assign(c['accent'], 'button.background badge.background progressBar.background activityBarBadge.background '
           'activityBar.activeBorder tab.activeBorderTop list.highlightForeground terminal.tab.activeBorder')
    assign(c['accent'] + '80', 'focusBorder scrollbarSlider.activeBackground')
    assign(c['accent'] + '30', 'list.activeSelectionBackground menu.selectionBackground editorSuggestWidget.selectedBackground')
    assign(c['accent'] + '20', 'list.focusBackground list.hoverBackground editor.selectionHighlightBackground')
    assign(c['muted'] + '40', 'panel.border terminal.border scrollbarSlider.background list.inactiveSelectionBackground')
    assign(c['selection'] + '80', 'selection.background')
    assign(c['blue'], 'textLink.foreground editorInfo.foreground button.hoverBackground')
    assign(c['green'], 'gitDecoration.addedResourceForeground gitDecoration.untrackedResourceForeground')
    assign(c['orange'], 'gitDecoration.modifiedResourceForeground')
    assign(c['yellow'], 'editorWarning.foreground gitDecoration.conflictingResourceForeground')
    assign(c['red'], 'errorForeground editorError.foreground gitDecoration.deletedResourceForeground')

    # Pair language-server tokens with TextMate fallbacks for the same roles.
    semantic, tokens = {}, []

    def syntax(role, names, scopes, style=None):
        settings = {'foreground': c[role]}
        if style:
            settings['fontStyle'] = style
        semantic.update(dict.fromkeys(names.split(), settings if style else c[role]))
        tokens.append({'scope': scopes.split(), 'settings': settings})

    syntax('muted', 'comment comment.documentation', 'comment', 'italic')
    syntax('foreground', 'variable variable.defaultLibrary type.defaultLibrary', 'variable support.type')
    syntax('dark_foreground', '', 'punctuation')
    syntax('cyan', 'parameter property property.readonly function.defaultLibrary macro',
           'variable.parameter variable.other.property support.function entity.name.function.preprocessor')
    syntax('bright_yellow', 'variable.readonly', 'variable.other.constant')
    syntax('orange', 'enumMember number boolean', 'constant.numeric constant.language.boolean variable.other.enummember')
    syntax('blue', 'function method namespace decorator', 'entity.name.function entity.name.namespace meta.function-call')
    syntax('yellow', 'class interface enum type typeParameter', 'entity.name.type entity.name.tag storage.type')
    syntax('bright_magenta', 'keyword', 'keyword storage.modifier constant.character.escape')
    syntax('bright_blue', 'operator', 'keyword.operator')
    syntax('green', 'string', 'string constant.character markup.inserted')
    syntax('bright_cyan', 'regexp', 'string.regexp markup.underline.link')
    syntax('red', '', 'invalid markup.deleted')
    theme = {'colors': colors, 'semanticHighlighting': True,
             'semanticTokenColors': semantic, 'tokenColors': tokens}
    return '${cacheDir}/wallbash/code.json\n' + json.dumps(theme, indent=2) + '\n'


def waybar(c):
    return '''$HOME/.config/waybar/theme.css
@define-color bar-bg {background};
@define-color main-bg {background};
@define-color main-fg {foreground};
@define-color wb-act-bg {accent};
@define-color wb-act-fg {background};
@define-color wb-hvr-bg {selection};
@define-color wb-hvr-fg {bright_foreground};
@define-color wb-color @main-fg;
@define-color wb-act-color @wb-act-fg;
@define-color wb-hvr-color @wb-hvr-fg;

#workspaces button.urgent, #temperature.critical, #battery.critical:not(.charging) {{
    background: {red};
    color: {bright_foreground};
}}
'''.format_map(c)


def rofi(c):
    # Omarchy's launcher uses 95% black and an 8% ivory selected row.
    return '''$HOME/.config/rofi/theme.rasi
* {{
    main-bg: {background}f2;
    main-fg: {foreground}ff;
    main-br: {accent}ff;
    main-ex: {mauve}ff;
    select-bg: {foreground}14;
    select-fg: {accent}ff;
    separatorcolor: transparent;
    border-color: transparent;
}}
'''.format_map(c)


def wallbash(c):
    # Each family has a primary, its matching text, then nine shades.
    # HyDE sources this file after the wallpaper cache. Cover every slot.
    families = (
        ('background foreground', 'background darker_background dark_background '
         'lighter_background hyprland_inactive_border muted dark_foreground light_foreground foreground'),
        ('selection bright_foreground', 'darker_background dark_background selection '
         'muted mauve magenta bright_magenta light_foreground bright_foreground'),
        ('lighter_background foreground', 'background dark_background lighter_background '
         'hyprland_inactive_border muted blue bright_blue cyan bright_cyan'),
        # Slots 7 and 8 also drive error text and the Kvantum highlight.
        ('accent background', 'background selection brown orange yellow bright_yellow '
         'red accent bright_foreground'),
    )
    data = ['dcol_mode="dark"', f'dcol_ansi_black="{c["background"][1:]}"',
            f'dcol_ansi_white="{c["foreground"][1:]}"']
    for n, (pair, shades) in enumerate(families, 1):
        data.append('')
        keys = [f'pry{n}', f'txt{n}', *(f'{n}xa{i}' for i in range(1, 10))]
        for key, role in zip(keys, (pair + ' ' + shades).split(), strict=True):
            value = c[role][1:]
            rgb = ','.join(map(str, bytes.fromhex(value)))
            data.append(f'dcol_{key}="{value}"')
            # Wallbash uses the captured opacity from the consuming template.
            data.append(f'dcol_{key}_rgba="rgba({rgb},\\1)"')
    return '\n'.join(data) + '\n'


def gtk_archive(c):
    """Only ship our overrides; GTK supplies the built-in base styles."""
    entries = {'Supernal/index.theme': '[Desktop Entry]\nType=X-GNOME-Metatheme\n'
               'Name=Supernal\n\n[X-GNOME-Metatheme]\nGtkTheme=Supernal\n'}
    base = {'3': 'Adwaita/gtk-contained-dark.css', '4': 'Default/Default-dark.css'}
    css = (ROOT / 'tools/gtk.css.in').read_text(encoding='utf-8')
    for version, resource in base.items():
        directory = f'Supernal/gtk-{version}.0'
        entries[directory + '/gtk.css'] = (
            f'@import url("resource:///org/gtk/libgtk/theme/{resource}");\n'
            + re.sub(r'\{(\w+)\}', lambda m: c[m[1]], css))
        entries[directory + '/gtk-dark.css'] = '@import url("gtk.css");\n'
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode='w', format=tarfile.USTAR_FORMAT) as archive:
        for name, text in sorted(entries.items()):
            content = text.encode('utf-8')
            member = tarfile.TarInfo(name)
            member.size = len(content)
            archive.addfile(member, io.BytesIO(content))
    return buffer.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='report drift without writing')
    args = parser.parse_args()
    c = tomllib.loads((ROOT / 'colors.toml').read_text(encoding='utf-8'))
    if c.pop('mode') != 'dark' or not re.fullmatch(
            r'#[0-9a-fA-F]{6} #[0-9a-fA-F]{6} \d+deg', c['hyprland_active_border']):
        parser.error('expected a dark palette and a two-stop Hyprland gradient')
    c['mauve'] = c['hyprland_active_border'].split()[1]
    for name, value in c.items():
        if name != 'hyprland_active_border' and not re.fullmatch(r'#[0-9a-fA-F]{6}', value):
            parser.error(f'invalid colour: {name}')
    outputs = {
        THEME / 'hypr.theme': borders(c).encode(),
        THEME / 'kitty.theme': kitty(c).encode(),
        THEME / 'code.theme': code(c).encode(),
        THEME / 'rofi.theme': rofi(c).encode(),
        THEME / 'waybar.theme': waybar(c).encode(),
        THEME / 'theme.dcol': wallbash(c).encode(),
        GTK: gtk_archive(c),
    }
    if args.check:
        for path, expected in outputs.items():
            if not path.is_file():
                raise SystemExit(f'Missing: {path.relative_to(ROOT)}')
            actual = path.read_bytes()
            # Different zlib versions can compress an identical tar differently.
            if (gzip.decompress(actual) if path == GTK else actual) != expected:
                raise SystemExit(f'Out of date: {path.relative_to(ROOT)}')
        print('Supernal: all theme files and GTK archive match the source palette.')
    else:
        for path, data in outputs.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(gzip.compress(data, compresslevel=9, mtime=0) if path == GTK else data)


if __name__ == '__main__':
    main()
