# Vizcraft theme

Night, glass and magenta, in dark and light: the look of [vizcraft.pl](https://vizcraftpl.github.io), packaged for the
web, data tools and desktop and mobile GUI frameworks.

![The theme in CSS, dark and light](preview/img/css.png)

Every format is generated from one file, [`tokens.json`](tokens.json), so the colours, corner sizes and fonts match
everywhere. Every format has both themes: **dark** (the default, for screens) and **light** (for print, PDFs and decks).
The values match the Vizcraft design system in [vizcraftpl/design-systems](https://github.com/vizcraftpl/design-systems/tree/main/vizcraft).

| Format | File | Use it |
|---|---|---|
| CSS | [`css/vizcraft.css`](css/vizcraft.css) | Link it and add `class="vz"` to `<body>`. `data-theme="light"` on any element switches it to light. |
| SCSS | [`scss/_vizcraft.scss`](scss/_vizcraft.scss) | `@use "vizcraft" as vz;` gives you `vz.color("magenta-text", "light")`, gradient functions and `card`, `panel` and `highlight-border` mixins. |
| Tailwind CSS v3 | [`tailwind/vizcraft-preset.js`](tailwind/vizcraft-preset.js) | `presets: [require('./vizcraft-preset.js')]`, plus [`vizcraft-vars.css`](tailwind/vizcraft-vars.css) for the colour variables. |
| Tailwind CSS v4 | [`tailwind/vizcraft.css`](tailwind/vizcraft.css) | `@import "./vizcraft.css";` after `@import "tailwindcss";` |
| Power BI | [`powerbi/`](powerbi) | View › Themes › Browse for themes: `Vizcraft-Dark.json` or `Vizcraft-Light.json`. |
| Tkinter / ttk | [`tk/vizcraft_ttk/`](tk/vizcraft_ttk) | `vizcraft_ttk.set_theme(root)` or `set_theme(root, "light")` |
| Qt Widgets | [`qt/`](qt) | `app.setStyleSheet(...)` with `vizcraft-dark.qss` or `vizcraft-light.qss`, for PySide, PyQt or C++. |
| WPF | [`wpf/`](wpf) | Merge `VizcraftDark.xaml` or `VizcraftLight.xaml` into `App.xaml`. |
| Jetpack Compose | [`compose/VizcraftTheme.kt`](compose/VizcraftTheme.kt) | `VizcraftTheme(darkTheme = isSystemInDarkTheme()) { ... }` |
| Flutter | [`flutter/vizcraft_theme.dart`](flutter/vizcraft_theme.dart) | `MaterialApp(theme: vizcraftLightTheme(), darkTheme: vizcraftDarkTheme())` |
| VS Code | [`vscode/`](vscode) | One extension with Vizcraft Dark and Vizcraft Light. |
| matplotlib | [`matplotlib/`](matplotlib) | `plt.style.use(".../vizcraft-dark.mplstyle")` or `vizcraft-light.mplstyle` |
| Grafana | [`grafana/`](grafana) | Mount `vizcraft-theme-app/` as a Grafana plugin. Dark only. |
| Design tokens | [`tokens.json`](tokens.json) | W3C design-tokens format, for Figma Tokens / Style Dictionary. |

## Palette

| Token | Dark | Light | Used for |
|---|---|---|---|
| `bg` | `#0D1117` | `#F6F8FA` | Page and app background |
| `surface` | `#161B22` | `#FFFFFF` | Panels, cards, sections |
| `surfaceHi` | `#1C2128` | `#F6F8FA` | Anything nested in a panel: cards, KPI tiles, charts, inputs |
| `surfaceTop` | `#262C36` | `#EAEEF2` | Hover, pressed, menus, popovers |
| `border` | `#30363D` | `#D0D7DE` | Panel and card borders, dividers |
| `controlBorder` | `#828B95` | `#656D76` | Input outlines |
| `text` | `#E6EDF3` | `#1F2328` | Body text |
| `muted` | `#8B949E` | `#59636E` | Secondary text |
| `faint` | `#828B95` | `#656D76` | Dates, axis labels, placeholders |
| `magenta` | `#AD1457` | `#AD1457` | Brand fill: badges, selected items, lines |
| `magentaText` | `#F0479F` | `#F0479F` | Links, section titles, the secondary button |
| `magentaBright` | `#E91E8C` | `#E91E8C` | Gradient stops, button gradient, graphics |
| `cyan` / `green` / `amber` | `#00BCD4` / `#3FB950` / `#D29922` | `#00BCD4` / `#3FB950` / `#D29922` | Accents 2-4 |
| `focus` | `#00BCD4` | `#007A87` | Keyboard focus ring only |
| `positive` / `negative` | `#3FB950` / `#FF7B72` | `#1A7F37` / `#CF222E` | Status, always with ▲ / ▼ / ✕ and a word |

- **Accents:** both themes use the same bright accents, so the brand looks the same in light and dark. Only `magenta` (fills), `focus` and the status colours keep deeper shades on light.
- **Contrast:**
  - Dark: every text colour passes 4.5:1. White on `magenta` is 6.9:1.
  - Light: `text`, `muted` and `faint` pass, and so do `focus` and the status colours. The bright accents don't pass as text on white: `magentaText` is 3.4:1, `cyan` 2.3:1, `green` and `amber` 2.5:1, and the primary button's white label drops to 4.2:1 at its bright end.
  - So on light, use accent colours for large titles, outlines, fills and graphics, and keep small body text in `text` / `muted`. In print, PDFs and decks, check small coloured text before you ship it.
- **Gradients:**
  - Brand: `magentaBright → cyan`, left to right. Used on the section underline, timeline and progress bars.
  - Button: `magentaButton → magenta → magentaDeep` at 135°. Used on the primary button.
  - Highlight: `magentaBright → cyan → amber`. On the web it's the rotating border of the active item; elsewhere it's a still outline.
- **Chart series**, in fixed order (the 5th is Other):
  - Dark: `#E91E8C #00A5BB #C78B18 #4CAF7A #8B949E`.
  - Light: the same, `#E91E8C #00A5BB #C78B18 #4CAF7A`, with `#8C959F` for Other.
  - The series were checked for colour-blind separation. The closest pair needs a legend and direct labels, so always use them. On light they're about 3:1 against the card: bars read fine, but keep lines at 2 px or more.
- **Heatmaps:** a five-step magenta ramp, low to high.
  - Dark: `#8A2F60` to `#FBB6D5`.
  - Light: `#EE8DBA` to `#6A0B34`.
- **Corner radius:**
  - 6 px: bars and underlines.
  - 10 px: buttons and inputs.
  - 12 px: cards.
  - 24 px: panels.
  - Pill: tabs, tags, badges and nav. Pills are filters and labels, never actions.
- **Fonts:** Space Grotesk for headings and numbers, Inter for everything else (both Google Fonts), with system fallbacks.

## The formats

### CSS

```html
<link rel="stylesheet" href="css/vizcraft.css">
<body class="vz">                      <!-- dark; add data-theme="light" to <html> or any container for light -->
  <section class="vz-panel">
    <h2 class="vz-section-title">Projects</h2><div class="vz-underline"></div>
    <div class="vz-card vz-kpi vz-active">…</div>
    <button class="vz-btn vz-btn-primary">Download CV</button>
    <button class="vz-btn vz-btn-secondary">Open portfolio</button>
  </section>
</body>
```

- **Components:**
  - Surfaces: `vz-panel`, `vz-card`.
  - The active highlight: `vz-active`, `aria-selected` tabs, `aria-current` cards and nav links. It's a rotating gradient border with a breathing glow, and it stops under reduced motion.
  - Buttons: `vz-btn-primary`, `vz-btn-secondary`.
  - Pills: `vz-tab` + `vz-badge`, `vz-nav`, `vz-segment`, `vz-tag` (`--cyan`, `--green`, `--amber`).
  - Fields: `vz-field`, `vz-input`.
  - Data: `vz-kpi`, `vz-table`, `vz-progress__track` / `__fill`, `vz-legend`, `vz-bar`, `vz-tooltip`.
  - Content: `vz-section-title`, `vz-underline`, `vz-timeline`.
- **Variables:** every colour is a CSS variable, for example `--vz-magenta-text`, and so are the chart colours (`--vz-data-1…5`, `--vz-seq-1…5`). There are also `--vz-radius-*`, `--vz-space-*` and the glow shadows.
- **Fonts:** the file imports Space Grotesk and Inter from Google Fonts. Remove the `@import` line if you host them yourself.
- **Live demo:** [`preview/index.html`](preview/index.html).

### Tailwind CSS

The classes are the same in v3 and v4, and they follow the theme because they read CSS variables:
- Colours: `bg-vz-surface`, `text-vz-magenta-text`, `border-vz-border`.
- Chart colours: `bg-vz-data-1` … `bg-vz-data-5`.
- Shape and effects: `rounded-vz-card`, `bg-vz-brand`, `bg-vz-button`, `shadow-vz-glow`.
- Fonts: `font-vz`, `font-vz-display`.

### Power BI

Power BI Desktop: **View › Themes › Browse for themes** and pick `powerbi/Vizcraft-Dark.json` or `Vizcraft-Light.json`. Each theme sets these:
- **Page:** background, and cards with 12 px corners.
- **Charts:** the series colours in order, and the magenta ramp for colour scales.
- **Tables and matrices:** colours for rows, headers and totals.
- **Text:** the classes for titles, headers and labels (Segoe UI, since Power BI has no Inter by default).

### Tkinter / ttk

![Tk, dark and light](preview/img/tk-dark.png) ![](preview/img/tk-light.png)

```python
import tkinter as tk
from tkinter import ttk
import vizcraft_ttk                 # copy tk/vizcraft_ttk next to your code

vizcraft_ttk.enable_dpi_awareness()  # Windows: sharp at 125-200 %
root = tk.Tk()
vizcraft_ttk.set_theme(root)         # or set_theme(root, "light"); call again to switch

ttk.Label(root, text="PROJECTS", style="Title.TLabel").pack(anchor="w")
vizcraft_ttk.underline(root).pack(anchor="w")
card = vizcraft_ttk.card(root, active=True)          # gradient outline + glow
ttk.Label(card, text="Dashboards", style="Card.Muted.TLabel").pack(anchor="w")
ttk.Label(card, text="128", style="Card.Kpi.TLabel").pack(anchor="w")
card.pack(fill="x")
ttk.Button(root, text="Download CV", style="Primary.TButton").pack(side="right")
```

The base is [Sun Valley](https://github.com/rdbende/Sun-Valley-ttk-theme), recoloured: greys take Vizcraft's blue-grey and the blue accent becomes magenta. On top of it, `vizcraft_ttk` draws Vizcraft's own widgets with Pillow from the palette, at the screen's scale, so they stay sharp at 100-200 %:
- **Buttons:** `Primary.TButton` has the magenta gradient with a soft glow. `Secondary.TButton` is the magenta outline. Both are 10 px rounded rectangles with hover, pressed, focus (cyan ring) and disabled states.
- **Cards:** `vizcraft_ttk.card(parent)` makes a nested card, and `card(parent, active=True)` adds the gradient outline and glow. The helper sets the inner padding, since ttk frames only take it from the widget.
- **Pills:** `Pill.TRadiobutton` for tabs and filters; the selected one gets the gradient outline. `Segment.TFrame` + `Segment.TRadiobutton` make the EN / PL switch; the selected option is magenta.
- **Tags:** `Tag.TLabel`, `Tag.Cyan.TLabel`, `Tag.Green.TLabel`, `Tag.Amber.TLabel`. On a card, use the `Card.Tag.*` versions.
- **Progress bar:** the default `Horizontal.TProgressbar` gets the brand gradient on a pill track.
- **Text:** `Title.TLabel` (magenta, Space Grotesk), `Display.TLabel`, `Muted.TLabel`, `Faint.TLabel`. On cards: `Card.TLabel`, `Card.Muted.TLabel`, `Card.Kpi.TLabel`, `Card.Positive.TLabel`, `Card.Negative.TLabel`. Plus `vizcraft_ttk.underline(parent)`, the gradient bar under a section title.
- **Fonts:** Inter and Space Grotesk are bundled in `tk/vizcraft_ttk/fonts` (SIL OFL 1.1) and registered for your process only (Windows, Linux, macOS). Nothing is installed, and Tk's default font becomes Inter.
- **Dependencies:** `numpy` and `Pillow` for the drawn widgets and rounded corners. Without them you get the recoloured Sun Valley widgets and flat fallbacks.
- **Still there:** Sun Valley's `Accent.TButton`, `Switch.TCheckbutton` and `Toggle.TButton`. Entries, comboboxes, sliders, checkboxes and trees keep their recoloured Sun Valley look.
- **Not in Tk:** the rotating highlight is a still gradient outline here, and pills have no count badge.
- **Colours:** `vizcraft_ttk.COLORS["dark"]` and `["light"]` hold the palette for your own canvases.
- **Demo:** `python tk/demo.py` or `python tk/demo.py light`.

### Qt Widgets

![Qt, dark and light](preview/img/qt-dark.png) ![](preview/img/qt-light.png)

```python
QDir.addSearchPath("vizcraft", "path/to/qt/icons/dark")           # checkbox tick and drop-down arrow
app.setStyleSheet(Path("path/to/qt/vizcraft-dark.qss").read_text(encoding="utf-8"))
button.setProperty("primary", True)                                # the gradient button
```

- **Buttons:** a plain `QPushButton` is the secondary (outline) button. Set the `primary` property for the gradient one.
- **Properties:** `card` and `active` on a `QFrame`, and `title` or `muted` on a `QLabel`.
- It works with PySide6, PyQt and C++ Qt. To see it, run `python qt/demo.py [light]` (needs PySide6).

### WPF

Add one of the two files to `App.xaml`. To switch themes, swap the file:

```xml
<Application.Resources>
  <ResourceDictionary>
    <ResourceDictionary.MergedDictionaries>
      <ResourceDictionary Source="VizcraftDark.xaml"/>
    </ResourceDictionary.MergedDictionaries>
  </ResourceDictionary>
</Application.Resources>
```

- **Styled by default:** `Button` (the outline style), `TextBox`, `CheckBox`, `ProgressBar`, `ToolTip` and `ComboBox` (colours only).
- **Named styles:** `VzPrimaryButton`, `VzCard` and `VzActiveCard` (both `Border`), `VzToggle` (a `ToggleButton` pill), `VzMuted` and `VzTitle` (both `TextBlock`).
- **Brushes:** `VzMagentaBrush`, `VzButtonBrush`, `VzBrandBrush`, `VzHighlightBrush` and the rest of the palette.
- **Demo without building:** `powershell -STA -File wpf\Demo.ps1 [-Light]`.

### Jetpack Compose

Copy `compose/VizcraftTheme.kt` into your app and change its `package` line. It gives you:
- **`VizcraftTheme(darkTheme) { }`:** Material 3 colour schemes for both themes, and shapes.
- **`VizcraftDark` / `VizcraftLight`:** the colours, chart lists and gradient brushes. Inside the theme, `LocalVizcraft.current` gives you the active one.
- **Components:** `PrimaryButton`, `SecondaryButton` and `VizcraftCard(active)`.

### Flutter

```dart
import 'vizcraft_theme.dart';
MaterialApp(theme: vizcraftLightTheme(), darkTheme: vizcraftDarkTheme(), themeMode: ThemeMode.dark, home: ...);
```

- **Themes:** Material 3 `ThemeData` that covers cards, buttons, inputs, sliders, progress bars, chips and tooltips.
- **Colours:** `VizcraftDark` and `VizcraftLight`, with their gradients.
- **Widget:** `PrimaryButton`.
- **Version:** needs Flutter 3.27 or later.

### VS Code

Run `npx @vscode/vsce package` in `vscode/`, then install the `.vsix` it makes. You get two themes, Vizcraft Dark and Vizcraft Light. Colours in code:
- Keywords magenta.
- Strings cyan.
- Numbers amber.
- Types green.
- Functions violet.
- Comments faint grey.

### matplotlib

![matplotlib, dark and light](preview/img/mpl.png)

```python
plt.style.use("path/to/matplotlib/vizcraft-dark.mplstyle")   # or vizcraft-light.mplstyle
```

The colour cycle is the four chart series in order. For an Other series, use the 5th colour from `tokens.json`.

### Grafana

Grafana has no setting for custom CSS, so the theme ships as a small app plugin that preloads on every page and only adds its stylesheet. Grafana keeps its stock image.

1. Mount or copy [`grafana/vizcraft-theme-app/`](grafana/vizcraft-theme-app) to `/var/lib/grafana/plugins/vizcraft-theme-app`.
2. Copy [`grafana/vizcraft-theme.yaml`](grafana/vizcraft-theme.yaml) to Grafana's `provisioning/plugins/` to enable it.
3. Allow the unsigned plugin and use the dark theme:

```yaml
GF_PLUGINS_ALLOW_LOADING_UNSIGNED_PLUGINS: vizcraft-theme-app
GF_USERS_DEFAULT_THEME: dark
```

It gives glass panels with 24 px corners, Space Grotesk magenta titles with the magenta-to-cyan underline, pill dashboard links, a gradient Edit button and the polygon background. Fonts are bundled, so nothing loads from a CDN.

- **Dark only:** no light version yet.
- **Selectors:** it targets Grafana's `data-testid` attributes, which can change between Grafana versions. Written for Grafana 13.4.
- **Cache:** after changing `vizcraft.css`, bump `?v=` in `module.js` so browsers fetch the new file.

## Changing the theme

1. Edit `tokens.json`.
2. Run `python build.py`. It uses only the standard library.
3. Run `python build.py --check` to confirm the generated files match the tokens. CI can use it too.

The Tk theme in `tk/` is the exception. Its base colours are baked into Sun Valley's sprite sheets, recoloured by `tk/make_tk_theme.py` (needs `sv-ttk`, `numpy` and `pillow`). The Vizcraft widgets read `tk/vizcraft_ttk/palette.py`, which `build.py` generates like everything else.

The Grafana plugin is also an exception: `grafana/vizcraft-theme-app/vizcraft.css` is written by hand from the CSS tokens, so update it yourself when the tokens change.

## How it was checked

| Format | Check |
|---|---|
| CSS | Rendered in Chromium (Playwright): [`preview/index.html`](preview/index.html), screenshot above. |
| Tailwind v3 (3.4.17) | Built with the preset; generated classes inspected. |
| Tailwind v4 (4.1.11) | Built with the CSS; generated classes inspected. |
| Power BI | Valid JSON with the same property names as the GlowJob theme, which was validated against Microsoft's schema. Not opened in Power BI Desktop. |
| Tk | Rendered with Tk 8.6 under Xvfb at 100 % and 200 % (screenshots above). |
| Qt | Rendered with PySide6 6.12 (screenshots above). |
| WPF | XAML is well-formed. Not rendered: no Windows was available. |
| VS Code | Packaged with vsce 3.2.1. |
| matplotlib | Rendered with matplotlib 3.11 (screenshot above). |
| Grafana | Stylesheet previewed live in Grafana 13.4. Plugin loading itself not yet confirmed on a running Grafana. |
| Compose | Not compiled: no Android toolchain was available. |
| Flutter | Not compiled: no Flutter SDK was available. |

## Licence

Copyright 2026 Vizcraft.pl Jacek Jabłonowski, licensed under the [Apache License 2.0](LICENSE).

"Vizcraft" and the Bar V logo are trademarks of Vizcraft.pl Jacek Jabłonowski and are not licensed under Apache-2.0.

The Tk theme in `tk/vizcraft_ttk/tcl` is a modified version of the Sun Valley ttk theme by rdbende. Sun Valley is under the MIT licence; see [NOTICE](NOTICE).
The fonts in `tk/vizcraft_ttk/fonts` and `grafana/vizcraft-theme-app/fonts` (Inter, Space Grotesk) are under the SIL Open Font License 1.1.
