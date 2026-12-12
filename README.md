# Schiefersand Icons

105 feine Linien-Icons für Home Assistant, passend zum
[Schiefersand-Theme](https://github.com/cheinisch/schiefersand-theme) und zu den
[Schiefersand Cards](https://github.com/cheinisch/schiefersand-cards).

![Alle Schiefersand Icons](images/icons.png)

## Installation über HACS

1. HACS → ⋮ → **Benutzerdefinierte Repositories**.
2. `https://github.com/cheinisch/schiefersand-icons` eintragen, Typ **Dashboard**.
3. **Schiefersand Icons** herunterladen und den Browser neu laden.

## Von Hand

`schiefersand-icons.js` nach `config/www/` kopieren und unter *Einstellungen → Dashboards → Ressourcen*
`/local/schiefersand-icons.js` als **JavaScript-Modul** hinzufügen.

## Verwenden

Überall, wo Home Assistant ein Icon erwartet, mit dem Präfix `sand:`:

```yaml
type: tile
entity: light.wohnzimmer
icon: sand:sofa
```

## Icons in den Seiten-Reitern

Home Assistant zeichnet die Reiter oft, bevor Ressourcen geladen sind; `sand:`-Icons bleiben dort dann leer.
Abhilfe: das Icon-Set zusätzlich früh laden und Home Assistant neu starten.

```yaml
frontend:
  extra_module_url:
    - /hacsfiles/schiefersand-icons/schiefersand-icons.js
```

## Alle Namen

`activity`, `air-vent`, `app-window`, `arrow-left`, `bath`, `battery`, `battery-charging`, `battery-full`, `bed-double`, `bell`, `blinds`, `briefcase`, `calendar`, `camera`, `car`, `car-front`, `check`, `chevron-left`, `chevron-right`, `clock`, `cloud`, `cloud-drizzle`, `cloud-fog`, `cloud-lightning`, `cloud-moon`, `cloud-rain`, `cloud-snow`, `cloud-sun`, `cpu`, `database`, `door-closed`, `door-open`, `droplets`, `fan`, `fence`, `flame`, `fuel`, `gamepad-2`, `gauge`, `hard-drive`, `heater`, `home`, `info`, `lamp`, `lamp-ceiling`, `lamp-desk`, `lamp-floor`, `lamp-wall-up`, `layout-dashboard`, `layout-grid`, `leaf`, `lightbulb`, `lightbulb-off`, `lock`, `mail`, `maximize`, `menu`, `microwave`, `minus`, `monitor`, `moon`, `music`, `network`, `package`, `panel-left`, `pause`, `play`, `plug`, `plus`, `power`, `rabbit`, `refrigerator`, `router`, `server`, `settings`, `shield`, `shield-check`, `smartphone`, `snowflake`, `sofa`, `solar-panel`, `sparkles`, `spotlight`, `sun`, `sunrise`, `sunset`, `tablet`, `thermometer`, `thermometer-sun`, `trash-2`, `trees`, `triangle-alert`, `tv`, `umbrella`, `unlock`, `user`, `users`, `utensils`, `utility-pole`, `warehouse`, `washing-machine`, `wifi`, `wind`, `x`, `zap`

## Neu bauen

```bash
pip install skia-pathops svgelements
npm install lucide-static
python3 tools/build.py node_modules/lucide-static/icons
```

Weitere Icons: Namen in `tools/build.py` ergänzen und neu bauen.

## Lizenz

Code: AGPL-3.0 (`LICENSE`). Die Icon-Formen basieren auf [Lucide](https://lucide.dev)
und stehen unter der ISC-Lizenz (`LICENSE-LUCIDE`).
