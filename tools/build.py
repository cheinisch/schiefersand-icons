#!/usr/bin/env python3
"""Erzeugt schiefersand-icons.js aus den Lucide-Icons.

Home Assistant zeichnet Icons als gefüllte Fläche. Lucide besteht aus Linien,
deshalb wird jede Linie hier in eine Fläche umgerechnet.

    pip install skia-pathops svgelements
    npm install lucide-static
    python3 tools/build.py node_modules/lucide-static/icons
"""
import json
import pathlib
import sys

import pathops
from svgelements import SVG, Close, CubicBezier, Line, Move, Path, QuadraticBezier, Shape

STROKE = 1.75  # etwas feiner als das Original (2), passend zum ruhigen Stil

ICONS = """
home layout-grid layout-dashboard settings panel-left maximize tablet monitor smartphone menu
lightbulb lightbulb-off lamp lamp-desk lamp-floor lamp-ceiling lamp-wall-up spotlight sparkles
sofa bed-double bath utensils gamepad-2 trees car car-front fence warehouse door-open door-closed
app-window blinds lock unlock shield shield-check bell camera
thermometer thermometer-sun droplets wind gauge umbrella sun moon sunset sunrise
cloud cloud-sun cloud-moon cloud-rain cloud-drizzle cloud-snow cloud-lightning cloud-fog
zap plug battery battery-charging battery-full solar-panel utility-pole leaf fuel
server hard-drive router wifi cpu network database activity
calendar clock user users briefcase rabbit music tv power play pause
chevron-left chevron-right arrow-left plus minus check x triangle-alert info
washing-machine refrigerator microwave air-vent fan heater flame snowflake trash-2 mail package
""".split()


def to_skia(svg_file):
    path = pathops.Path()
    for element in SVG.parse(str(svg_file), reify=True).elements():
        if not isinstance(element, Shape):
            continue
        shape = Path(element)
        shape.approximate_arcs_with_cubics()
        for seg in shape:
            if isinstance(seg, Move):
                path.moveTo(seg.end.x, seg.end.y)
            elif isinstance(seg, Close):
                path.close()
            elif isinstance(seg, Line):
                path.lineTo(seg.end.x, seg.end.y)
            elif isinstance(seg, CubicBezier):
                path.cubicTo(seg.control1.x, seg.control1.y, seg.control2.x, seg.control2.y, seg.end.x, seg.end.y)
            elif isinstance(seg, QuadraticBezier):
                path.quadTo(seg.control.x, seg.control.y, seg.end.x, seg.end.y)
    return path


def number(value):
    return f"{value:.3f}".rstrip("0").rstrip(".") or "0"


def outline(svg_file):
    path = to_skia(svg_file)
    path.stroke(STROKE, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4)
    path.convertConicsToQuads()
    path = pathops.simplify(path, fix_winding=True)
    commands = {
        pathops.PathVerb.MOVE: "M", pathops.PathVerb.LINE: "L", pathops.PathVerb.QUAD: "Q",
        pathops.PathVerb.CUBIC: "C", pathops.PathVerb.CLOSE: "Z",
    }
    return "".join(commands[verb] + " ".join(f"{number(x)} {number(y)}" for x, y in points) for verb, points in path)


def main():
    source = pathlib.Path(sys.argv[1])
    paths = {name: outline(source / f"{name}.svg") for name in sorted(set(ICONS)) if (source / f"{name}.svg").exists()}
    missing = sorted(set(ICONS) - set(paths))
    if missing:
        print("Nicht in Lucide vorhanden:", ", ".join(missing))
    js = f"""// Schiefersand Icons für Home Assistant, Präfix "sand:"
// Erzeugt mit tools/build.py. Nicht von Hand ändern.
// Die Formen basieren auf Lucide (https://lucide.dev), ISC-Lizenz, siehe LICENSE-LUCIDE.
const ICONS = {json.dumps(paths, separators=(",", ":"))};

window.customIcons = window.customIcons || {{}};
window.customIcons.sand = {{
    getIcon: async name => ({{ viewBox: "0 0 24 24", path: ICONS[name] || "" }}),
    getIconList: async () => Object.keys(ICONS).map(name => ({{ name }})),
}};
"""
    pathlib.Path(__file__).resolve().parent.parent.joinpath("schiefersand-icons.js").write_text(js)
    print(len(paths), "Icons geschrieben")


if __name__ == "__main__":
    main()
