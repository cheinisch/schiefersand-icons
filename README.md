# Schiefersand Icons

105 fine line icons for Home Assistant, matching the
[Schiefersand theme](https://github.com/cheinisch/schiefersand-theme) and the
[Schiefersand Cards](https://github.com/cheinisch/schiefersand-cards).

**[Live demo](https://dev.christian-heinisch.de/ha/schiefersand)** – the dashboard in the Schiefersand design, clickable in the browser.

![All Schiefersand icons](images/icons.png)

## Installation via HACS

1. HACS → ⋮ → **Custom repositories**.
2. Enter `https://github.com/cheinisch/schiefersand-icons`, type **Dashboard**.
3. Download **Schiefersand Icons** and reload the browser.

## Manual

Copy `schiefersand-icons.js` to `config/www/` and add `/local/schiefersand-icons.js` as a
**JavaScript module** under *Settings → Dashboards → Resources*.

## Usage

Wherever Home Assistant expects an icon, use the prefix `sand:`:

```yaml
type: tile
entity: light.living_room
icon: sand:sofa
```

## Icons in the view tabs

Home Assistant often draws the tabs before resources are loaded; `sand:` icons then stay empty there.
Fix: additionally load the icon set early and restart Home Assistant.

```yaml
frontend:
  extra_module_url:
    - /hacsfiles/schiefersand-icons/schiefersand-icons.js
```

## All names

`activity`, `air-vent`, `app-window`, `arrow-left`, `bath`, `battery`, `battery-charging`, `battery-full`, `bed-double`, `bell`, `blinds`, `briefcase`, `calendar`, `camera`, `car`, `car-front`, `check`, `chevron-left`, `chevron-right`, `clock`, `cloud`, `cloud-drizzle`, `cloud-fog`, `cloud-lightning`, `cloud-moon`, `cloud-rain`, `cloud-snow`, `cloud-sun`, `cpu`, `database`, `door-closed`, `door-open`, `droplets`, `fan`, `fence`, `flame`, `fuel`, `gamepad-2`, `gauge`, `hard-drive`, `heater`, `home`, `info`, `lamp`, `lamp-ceiling`, `lamp-desk`, `lamp-floor`, `lamp-wall-up`, `layout-dashboard`, `layout-grid`, `leaf`, `lightbulb`, `lightbulb-off`, `lock`, `mail`, `maximize`, `menu`, `microwave`, `minus`, `monitor`, `moon`, `music`, `network`, `package`, `panel-left`, `pause`, `play`, `plug`, `plus`, `power`, `rabbit`, `refrigerator`, `router`, `server`, `settings`, `shield`, `shield-check`, `smartphone`, `snowflake`, `sofa`, `solar-panel`, `sparkles`, `spotlight`, `sun`, `sunrise`, `sunset`, `tablet`, `thermometer`, `thermometer-sun`, `trash-2`, `trees`, `triangle-alert`, `tv`, `umbrella`, `unlock`, `user`, `users`, `utensils`, `utility-pole`, `warehouse`, `washing-machine`, `wifi`, `wind`, `x`, `zap`

## Rebuilding

```bash
pip install skia-pathops svgelements
npm install lucide-static
python3 tools/build.py node_modules/lucide-static/icons
```

More icons: add the names in `tools/build.py` and rebuild.

## License

Code: AGPL-3.0 (`LICENSE`). The icon shapes are based on [Lucide](https://lucide.dev)
and are licensed under the ISC license (`LICENSE-LUCIDE`).
