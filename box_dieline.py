#!/usr/bin/env python3
"""Generate kerf-compensated laser-cut finger-joint box dimensions and SVG preview."""
import argparse, json

def calc_box(width_mm: float, depth_mm: float, height_mm: float, thickness_mm: float, kerf_mm: float = 0.15, tab_mm: float = 12.0) -> dict:
    tabs_w = max(3, int(round(width_mm / tab_mm)) | 1)
    tabs_d = max(3, int(round(depth_mm / tab_mm)) | 1)
    tabs_h = max(3, int(round(height_mm / tab_mm)) | 1)
    return {
        "outer_mm": [width_mm, depth_mm, height_mm],
        "inner_mm": [round(width_mm - 2 * thickness_mm, 2), round(depth_mm - 2 * thickness_mm, 2), round(height_mm - 2 * thickness_mm, 2)],
        "thickness_mm": thickness_mm,
        "kerf_mm": kerf_mm,
        "finger_tab_cut_mm": round(tab_mm + kerf_mm, 3),
        "finger_slot_cut_mm": round(tab_mm - kerf_mm, 3),
        "odd_tab_counts": {"width": tabs_w, "depth": tabs_d, "height": tabs_h},
    }

def build_svg(info: dict) -> str:
    w, d, h = info["outer_mm"]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w+d+40} {h+40}"><rect x="10" y="10" width="{w}" height="{h}" fill="none" stroke="#111" stroke-width="1"/><rect x="{w+25}" y="10" width="{d}" height="{h}" fill="none" stroke="#b45309" stroke-width="1"/></svg>'

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--width", type=float, default=120.0)
    ap.add_argument("--depth", type=float, default=80.0)
    ap.add_argument("--height", type=float, default=60.0)
    ap.add_argument("--thickness", type=float, default=3.0)
    ap.add_argument("--kerf", type=float, default=0.15)
    ap.add_argument("--svg", action="store_true")
    a = ap.parse_args()
    res = calc_box(a.width, a.depth, a.height, a.thickness, a.kerf)
    print(build_svg(res) if a.svg else json.dumps(res, indent=2))
