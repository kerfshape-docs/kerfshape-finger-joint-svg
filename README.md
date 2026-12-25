# kerfshape-finger-joint-svg

Zero-dependency laser-cutting kerf compensation and odd-count finger-joint box calculator with SVG panel output.

## Usage
```bash
python3 box_dieline.py --width 120 --depth 80 --height 60 --thickness 3.0 --kerf 0.15
```

| Material | Nominal | Actual Typical | Starter Kerf |
|---|---|---|---|
| Baltic Birch | 3 mm (1/8") | 2.85–3.05 mm | 0.14–0.18 mm |
| Cast Acrylic | 3 mm | 2.8–3.1 mm | 0.12–0.16 mm |
| MDF | 6 mm (1/4") | 6.0–6.2 mm | 0.18–0.22 mm |

Free browser cut-list & dieline tool: [KerfShape Box Net Generator](https://kerfshape.com/box-net-generator/)
