"""Extract approximate UTM centroids for each space from PP-07 / PP-09 and
inject them into the corresponding fichas de registro.

Logic:
- The two plans carry a UTM WGS 84 19L grid drawn at scale 1:500.
- The center of each Roman-numeral label is used as the reference centroid
  (same point the existing contextual captures already highlight).
- The label center is converted from PDF coordinates to UTM using a linear
  fit over the grid labels visible on each sheet.
- The result is written into the row "Coordenadas aproximadas" of section
  3. LOCALIZACION Y ASOCIACION of each ficha.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import fitz


ROOT = Path(__file__).resolve().parents[2]
FICHAS_DIR = ROOT / "FICHAS_REGISTRO"

PDF_PP07 = (
    ROOT
    / "Nueva carpeta"
    / "PP-07 - PLANO DEL AREA DE ESTUDIO SECTOR I DISTRIBUCION DE ESPACIOS.pdf"
)
PDF_PP09 = (
    ROOT
    / "Nueva carpeta"
    / "PP-09 - PLANO DEL AREA DE ESTUDIO SECTOR II DISTRIBUCION DE ESPACIOS.pdf"
)

ROMAN_SERIES_SI = [
    "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
    "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX",
    "XXI", "XXII", "XXIII", "XXIV", "XXV", "XXVI", "XXVII", "XXVIII", "XXIX",
]
ROMAN_SERIES_SII = ROMAN_SERIES_SI + [
    "XXX", "XXXI", "XXXII", "XXXIII", "XXXIV", "XXXV",
]

ROMAN_PATTERN_SII = re.compile(
    r"^(?:I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII|XIII|XIV|XV|XVI|XVII|XVIII|XIX|XX|"
    r"XXI|XXII|XXIII|XXIV|XXV|XXVI|XXVII|XXVIII|XXIX|XXX|XXXI|XXXII|XXXIII|XXXIV|XXXV)$"
)
ROMAN_PATTERN_SI = re.compile(
    r"^(?:I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII|XIII|XIV|XV|XVI|XVII|XVIII|XIX|XX|"
    r"XXI|XXII|XXIII|XXIV|XXV|XXVI|XXVII|XXVIII|XXIX)$"
)

# Manual label centers (in rotated page coordinates), identical to the ones
# used by the capture-generation scripts so centroids stay aligned with the
# highlighted reference in each ficha.
MANUAL_CENTERS_PP07 = {
    "VII": (1350.3, 1376.3),
}
MANUAL_CENTERS_PP09 = {
    "X": (1325.0, 1028.0),
}


@dataclass
class AffineXY:
    """Axis-aligned affine transform: (px, py) -> (utm_e, utm_n)."""

    ax: float
    bx: float
    ay: float
    by: float

    def apply(self, px: float, py: float) -> tuple[float, float]:
        return (self.ax * px + self.bx, self.ay * py + self.by)


def _linear_fit(points: list[tuple[float, float]]) -> tuple[float, float]:
    n = len(points)
    if n < 2:
        raise ValueError("need >= 2 points for linear fit")
    sx = sum(p[0] for p in points)
    sy = sum(p[1] for p in points)
    sxx = sum(p[0] * p[0] for p in points)
    sxy = sum(p[0] * p[1] for p in points)
    denom = n * sxx - sx * sx
    a = (n * sxy - sx * sy) / denom
    b = (sy - a * sx) / n
    return a, b


def build_grid_transform(
    page: fitz.Page,
    easting_range: tuple[int, int],
    northing_range: tuple[int, int],
) -> AffineXY:
    """Fit PDF -> UTM using grid labels visible on the sheet.

    easting_range  -> (min, max) of valid easting labels on the main plan
    northing_range -> (min, max) of valid northing labels on the main plan
    """
    e_min, e_max = easting_range
    n_min, n_max = northing_range

    x_pairs: dict[float, float] = {}  # pdf_x -> utm_e
    y_pairs: dict[float, float] = {}  # pdf_y -> utm_n

    text_dict = page.get_text("dict")
    coord_pattern = re.compile(r"^\d{5,8}(?:[.,]\d+)?$")
    for block in text_dict["blocks"]:
        for line in block.get("lines", []):
            for span in line.get("spans", []):
                t = span["text"].strip()
                if not coord_pattern.match(t):
                    continue
                try:
                    value = float(t.replace(",", "."))
                except ValueError:
                    continue
                if value != round(value / 50) * 50:
                    continue  # only use round grid lines
                rect = fitz.Rect(span["bbox"]) * page.rotation_matrix
                cx = (rect.x0 + rect.x1) / 2
                cy = (rect.y0 + rect.y1) / 2
                if e_min <= value <= e_max:
                    x_pairs.setdefault(round(cx, 1), value)
                elif n_min <= value <= n_max:
                    y_pairs.setdefault(round(cy, 1), value)

    if len(x_pairs) < 2 or len(y_pairs) < 2:
        raise RuntimeError(
            f"not enough grid anchors (X={len(x_pairs)}, Y={len(y_pairs)})"
        )

    ax, bx = _linear_fit([(px, ue) for px, ue in x_pairs.items()])
    ay, by = _linear_fit([(py, un) for py, un in y_pairs.items()])
    return AffineXY(ax=ax, bx=bx, ay=ay, by=by)


def extract_label_centers(
    page: fitz.Page,
    pattern: re.Pattern[str],
) -> dict[str, list[tuple[float, float]]]:
    centers: dict[str, list[tuple[float, float]]] = {}
    text_dict = page.get_text("dict")
    for block in text_dict["blocks"]:
        for line in block.get("lines", []):
            for span in line.get("spans", []):
                label = span["text"].strip()
                if not pattern.match(label):
                    continue
                rect = fitz.Rect(span["bbox"]) * page.rotation_matrix
                cx = (rect.x0 + rect.x1) / 2
                cy = (rect.y0 + rect.y1) / 2
                centers.setdefault(label, []).append((cx, cy))
    return centers


def pick_center(
    label: str,
    candidates: list[tuple[float, float]],
    tiebreak: str = "top",
) -> tuple[float, float]:
    if len(candidates) == 1:
        return candidates[0]
    if tiebreak == "top":
        return sorted(candidates, key=lambda p: (p[1], p[0]))[0]
    return candidates[0]


def format_utm(e: float, n: float) -> str:
    return (
        f"Este {e:,.1f} m / Norte {n:,.1f} m (UTM 19L, WGS 84) "
        "\u2014 centroide de referencia tomado del r\u00f3tulo en el plano; "
        "pendiente de verificaci\u00f3n en campo"
    )


COORD_ROW_RE = re.compile(
    r"^(\|\s*\*\*Coordenadas aproximadas\*\*\s*\|)(.*?)(\|\s*)$",
    re.MULTILINE,
)


def update_ficha(path: Path, value_text: str) -> None:
    content = path.read_text(encoding="utf-8")
    new_row = rf"\g<1> {value_text} \g<3>"
    new_content, n = COORD_ROW_RE.subn(new_row, content, count=1)
    if n == 0:
        raise RuntimeError(f"row 'Coordenadas aproximadas' not found in {path.name}")
    if new_content != content:
        path.write_text(new_content, encoding="utf-8")


def _iter_sector(
    sector_dir: Path,
    prefix: str,
    roman_series: list[str],
) -> Iterable[tuple[str, int, Path]]:
    for index, label in enumerate(roman_series, start=1):
        ficha = sector_dir / f"{prefix}-R{index:02d}_ESPACIO_{label}.md"
        yield label, index, ficha


def process_sector_i() -> None:
    print("[Sector I] PP-07")
    doc = fitz.open(PDF_PP07)
    page = doc[0]
    transform = build_grid_transform(
        page,
        easting_range=(229200, 229500),
        northing_range=(8442750, 8443100),
    )
    print(
        f"  transform: ax={transform.ax:.5f} bx={transform.bx:.3f} "
        f"ay={transform.ay:.5f} by={transform.by:.3f}"
    )
    centers = extract_label_centers(page, ROMAN_PATTERN_SI)
    sector_dir = FICHAS_DIR / "SECTOR_I"
    for label, index, ficha in _iter_sector(sector_dir, "SI", ROMAN_SERIES_SI):
        if label in MANUAL_CENTERS_PP07:
            px, py = MANUAL_CENTERS_PP07[label]
            source = "manual"
        else:
            cands = centers.get(label, [])
            if not cands:
                print(f"  !! {label}: no candidates, skipping")
                continue
            px, py = pick_center(label, cands)
            source = "label"
        e, n = transform.apply(px, py)
        text = format_utm(e, n)
        update_ficha(ficha, text)
        print(f"  {ficha.name}: E={e:.1f}, N={n:.1f} ({source})")


def process_sector_ii() -> None:
    print("[Sector II] PP-09")
    doc = fitz.open(PDF_PP09)
    page = doc[0]
    transform = build_grid_transform(
        page,
        easting_range=(229350, 229650),
        northing_range=(8442550, 8442900),
    )
    print(
        f"  transform: ax={transform.ax:.5f} bx={transform.bx:.3f} "
        f"ay={transform.ay:.5f} by={transform.by:.3f}"
    )
    centers = extract_label_centers(page, ROMAN_PATTERN_SII)
    sector_dir = FICHAS_DIR / "SECTOR_II"
    for label, index, ficha in _iter_sector(sector_dir, "SII", ROMAN_SERIES_SII):
        if label in MANUAL_CENTERS_PP09:
            px, py = MANUAL_CENTERS_PP09[label]
            source = "manual"
        else:
            cands = centers.get(label, [])
            if not cands:
                print(f"  !! {label}: no candidates, skipping")
                continue
            # For SII, XXIX has a stray lower extraction; keep the upper one.
            px, py = pick_center(label, cands, tiebreak="top")
            source = "label"
        e, n = transform.apply(px, py)
        text = format_utm(e, n)
        update_ficha(ficha, text)
        print(f"  {ficha.name}: E={e:.1f}, N={n:.1f} ({source})")


def main() -> None:
    process_sector_i()
    process_sector_ii()


if __name__ == "__main__":
    main()
