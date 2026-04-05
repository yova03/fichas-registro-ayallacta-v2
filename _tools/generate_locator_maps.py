#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genera croquis de ubicación general (locator maps) para cada espacio de las
fichas SI-R* y SII-R*, a partir de los planos PP-07 y PP-09.

Cada imagen muestra el sector completo con un marcador rojo destacado sobre
la burbuja del espacio correspondiente, una flecha desde la esquina superior
izquierda, el número romano del espacio y el rótulo del conjunto asociado.

Luego inyecta el bloque de imagen en cada ficha, justo antes del bloque
"### Captura Contextual del Plano" ya existente.

Uso: python generate_locator_maps.py
"""

from __future__ import annotations

import io
import re
from pathlib import Path

import fitz
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]

SECTOR_I_DIR = ROOT / "SECTOR_I"
SECTOR_II_DIR = ROOT / "SECTOR_II"
LOCATOR_I_DIR = SECTOR_I_DIR / "LOCATORES_PP07"
LOCATOR_II_DIR = SECTOR_II_DIR / "LOCATORES_PP09"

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

ROMAN_PATTERN_SI = re.compile(
    r"^(?:I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII|XIII|XIV|XV|XVI|XVII|XVIII|XIX|XX|"
    r"XXI|XXII|XXIII|XXIV|XXV|XXVI|XXVII|XXVIII|XXIX)$"
)
ROMAN_PATTERN_SII = re.compile(
    r"^(?:I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII|XIII|XIV|XV|XVI|XVII|XVIII|XIX|XX|"
    r"XXI|XXII|XXIII|XXIV|XXV|XXVI|XXVII|XXVIII|XXIX|XXX|XXXI|XXXII|XXXIII|XXXIV|XXXV)$"
)

# Centros manuales (igual que en los scripts de captura de detalle).
MANUAL_CENTERS_PP07 = {"VII": (1350.3, 1376.3)}
MANUAL_CENTERS_PP09 = {"X": (1325.0, 1028.0)}

# Padding alrededor del bounding box de los labels (en unidades PDF).
PADDING_PDF = 40.0

# Escala de renderizado (2x es suficiente para el overview).
RENDER_SCALE = 2

# Conjuntos arquitectónicos por ficha (extraídos de SI-M01 y SII-M01).
CONJUNTO_SI = {
    "SI-R01": "A", "SI-R02": "A", "SI-R03": "A", "SI-R04": "A", "SI-R05": "A",
    "SI-R06": "A", "SI-R07": "A", "SI-R08": "A/B", "SI-R09": "B", "SI-R10": "B",
    "SI-R11": "B", "SI-R12": "B/C", "SI-R13": "B", "SI-R14": "B", "SI-R15": "B",
    "SI-R16": "B", "SI-R17": "B", "SI-R18": "C", "SI-R19": "C", "SI-R20": "C",
    "SI-R21": "C", "SI-R22": "C", "SI-R23": "C", "SI-R24": "A/F", "SI-R25": "D",
    "SI-R26": "E", "SI-R27": "E", "SI-R28": "E", "SI-R29": "E",
}
CONJUNTO_SII = {
    "SII-R01": "A", "SII-R02": "A", "SII-R03": "A", "SII-R04": "A", "SII-R05": "A",
    "SII-R06": "B", "SII-R07": "A", "SII-R08": "C", "SII-R09": "C", "SII-R10": "C",
    "SII-R11": "C", "SII-R12": "C", "SII-R13": "C", "SII-R14": "C", "SII-R15": "C",
    "SII-R16": "C", "SII-R17": "C", "SII-R18": "C", "SII-R19": "D", "SII-R20": "D",
    "SII-R21": "D", "SII-R22": "D", "SII-R23": "D", "SII-R24": "D", "SII-R25": "D",
    "SII-R26": "E", "SII-R27": "E", "SII-R28": "F", "SII-R29": "F", "SII-R30": "F",
    "SII-R31": "G", "SII-R32": "H", "SII-R33": "I", "SII-R34": "J", "SII-R35": "I",
}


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


def pick_center(candidates: list[tuple[float, float]]) -> tuple[float, float]:
    if len(candidates) == 1:
        return candidates[0]
    # Pick top-left by default
    return sorted(candidates, key=lambda p: (p[1], p[0]))[0]


def compute_sector_bbox(
    page: fitz.Page,
    all_centers: dict[str, tuple[float, float]],
) -> fitz.Rect:
    """Computa un bounding box que envuelve todos los labels + padding."""
    xs = [c[0] for c in all_centers.values()]
    ys = [c[1] for c in all_centers.values()]
    x0 = max(0.0, min(xs) - PADDING_PDF)
    y0 = max(0.0, min(ys) - PADDING_PDF)
    x1 = min(page.rect.width, max(xs) + PADDING_PDF)
    y1 = min(page.rect.height, max(ys) + PADDING_PDF)
    return fitz.Rect(x0, y0, x1, y1)


def get_font(size: int) -> ImageFont.FreeTypeFont:
    # Intenta cargar una fuente nítida del sistema; cae a la predeterminada
    # de PIL si no está disponible.
    candidates = [
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/Library/Fonts/Arial.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def draw_marker_and_annotations(
    image: Image.Image,
    marker_xy: tuple[float, float],
    roman: str,
    conjunto: str,
) -> None:
    """Dibuja marcador rojo, número romano, flecha desde esquina y rótulo
    de conjunto sobre la imagen renderizada."""
    draw = ImageDraw.Draw(image, "RGBA")
    mx, my = marker_xy

    # --- 1. Halo blanco grande para visibilidad ---
    halo_radius = 55
    draw.ellipse(
        (mx - halo_radius, my - halo_radius, mx + halo_radius, my + halo_radius),
        fill=(255, 255, 255, 210),
    )

    # --- 2. Círculo rojo (anillo + punto central) ---
    outer_r = 45
    draw.ellipse(
        (mx - outer_r, my - outer_r, mx + outer_r, my + outer_r),
        outline=(220, 20, 20, 255),
        width=7,
    )
    inner_r = 10
    draw.ellipse(
        (mx - inner_r, my - inner_r, mx + inner_r, my + inner_r),
        fill=(220, 20, 20, 255),
    )

    # --- 3. Flecha desde esquina superior izquierda ---
    arrow_start = (50, 50)
    # Apuntar al borde del marcador, no al centro
    dx = mx - arrow_start[0]
    dy = my - arrow_start[1]
    dist = (dx ** 2 + dy ** 2) ** 0.5
    if dist > 0:
        ux = dx / dist
        uy = dy / dist
        arrow_end = (mx - ux * (outer_r + 10), my - uy * (outer_r + 10))
        # Línea de la flecha (negra gruesa con borde blanco)
        draw.line([arrow_start, arrow_end], fill=(255, 255, 255, 230), width=12)
        draw.line([arrow_start, arrow_end], fill=(0, 0, 0, 255), width=6)
        # Punta de flecha
        import math
        angle = math.atan2(dy, dx)
        tip_len = 24
        tip_angle = math.radians(25)
        tip1 = (
            arrow_end[0] - tip_len * math.cos(angle - tip_angle),
            arrow_end[1] - tip_len * math.sin(angle - tip_angle),
        )
        tip2 = (
            arrow_end[0] - tip_len * math.cos(angle + tip_angle),
            arrow_end[1] - tip_len * math.sin(angle + tip_angle),
        )
        draw.polygon([arrow_end, tip1, tip2], fill=(0, 0, 0, 255))

    # --- 4. Número romano grande junto al marcador ---
    font_big = get_font(48)
    label_text = roman
    # Colocar la etiqueta al noreste del marcador
    label_x = mx + outer_r + 14
    label_y = my - outer_r - 10
    # Rectángulo blanco detrás del texto para contraste
    text_bbox = draw.textbbox((label_x, label_y), label_text, font=font_big)
    pad = 8
    draw.rectangle(
        (text_bbox[0] - pad, text_bbox[1] - pad, text_bbox[2] + pad, text_bbox[3] + pad),
        fill=(255, 255, 255, 235),
        outline=(220, 20, 20, 255),
        width=3,
    )
    draw.text((label_x, label_y), label_text, fill=(220, 20, 20, 255), font=font_big)

    # --- 5. Rótulo del conjunto debajo del marcador ---
    font_small = get_font(28)
    conjunto_text = f"Conjunto {conjunto}"
    conj_x = mx - outer_r - 12
    conj_y = my + outer_r + 14
    conj_bbox = draw.textbbox((conj_x, conj_y), conjunto_text, font=font_small)
    pad_c = 7
    draw.rectangle(
        (conj_bbox[0] - pad_c, conj_bbox[1] - pad_c, conj_bbox[2] + pad_c, conj_bbox[3] + pad_c),
        fill=(255, 255, 255, 230),
        outline=(0, 0, 0, 255),
        width=2,
    )
    draw.text((conj_x, conj_y), conjunto_text, fill=(0, 0, 0, 255), font=font_small)


def render_locator(
    page: fitz.Page,
    bbox: fitz.Rect,
    marker_pdf_xy: tuple[float, float],
    roman: str,
    conjunto: str,
    output_path: Path,
) -> None:
    """Renderiza el bbox del sector y overlay del marcador + anotaciones."""
    pix = page.get_pixmap(
        matrix=fitz.Matrix(RENDER_SCALE, RENDER_SCALE),
        clip=bbox,
        alpha=False,
    )
    image = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGBA")

    # Convertir coords PDF a coords de imagen renderizada
    rel_x = (marker_pdf_xy[0] - bbox.x0) * RENDER_SCALE
    rel_y = (marker_pdf_xy[1] - bbox.y0) * RENDER_SCALE

    draw_marker_and_annotations(image, (rel_x, rel_y), roman, conjunto)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    image.convert("RGB").save(output_path)


def locator_block(roman: str, index: int, sector_prefix: str, plano: str) -> str:
    """Construye el bloque markdown del croquis de ubicación."""
    rel_path = f"LOCATORES_{plano}/{sector_prefix}-R{index:02d}_LOCATOR.png"
    sector_name = "Sector I" if sector_prefix == "SI" else "Sector II"
    # plano viene sin guión (PP07/PP09) para rutas; texto visible usa guión.
    plano_display = f"PP-{plano[-2:]}"
    return (
        "### Croquis de Ubicación General\n\n"
        "<!-- LOCATOR_START -->\n"
        f"![Croquis de ubicación del Espacio {roman} en {plano_display}]({rel_path})\n\n"
        f"*Croquis de ubicación general del {sector_name} a partir de {plano_display}. "
        f"El marcador rojo señala la posición del Espacio {roman} dentro del plano sectorial.*\n"
        "<!-- LOCATOR_END -->\n\n"
    )


def inject_locator_into_ficha(
    ficha_path: Path,
    roman: str,
    index: int,
    sector_prefix: str,
    plano: str,
) -> None:
    """Inserta el bloque de locator justo antes del bloque de captura de detalle."""
    content = ficha_path.read_text(encoding="utf-8")
    block = locator_block(roman, index, sector_prefix, plano)
    start_marker = "<!-- LOCATOR_START -->"
    end_marker = "<!-- LOCATOR_END -->"

    # Si ya existe, reemplazar
    if start_marker in content and end_marker in content:
        start = content.index("### Croquis de Ubicación General")
        end = content.index(end_marker) + len(end_marker)
        while end < len(content) and content[end] in "\r\n":
            end += 1
        new_content = content[:start] + block + content[end:]
    else:
        # Insertar antes de "### Captura Contextual del Plano"
        anchor = "### Captura Contextual del Plano"
        if anchor not in content:
            raise ValueError(
                f"No se encontró '{anchor}' en {ficha_path.name}"
            )
        idx = content.index(anchor)
        new_content = content[:idx] + block + content[idx:]

    if new_content != content:
        ficha_path.write_text(new_content, encoding="utf-8")


def process_sector(
    pdf_path: Path,
    roman_series: list[str],
    pattern: re.Pattern[str],
    manual_centers: dict[str, tuple[float, float]],
    sector_dir: Path,
    locator_dir: Path,
    sector_prefix: str,
    plano: str,
    conjunto_map: dict[str, str],
) -> None:
    print(f"\n[{sector_prefix}] Procesando {pdf_path.name}")
    doc = fitz.open(pdf_path)
    page = doc[0]

    # Extraer centros de todos los labels
    all_cands = extract_label_centers(page, pattern)
    chosen: dict[str, tuple[float, float]] = {}
    for label in roman_series:
        if label in manual_centers:
            chosen[label] = manual_centers[label]
        else:
            cands = all_cands.get(label, [])
            if not cands:
                print(f"  !! {label}: sin candidatos")
                continue
            chosen[label] = pick_center(cands)

    # Computar bbox del sector
    bbox = compute_sector_bbox(page, chosen)
    print(f"  bbox sectorial: ({bbox.x0:.0f},{bbox.y0:.0f})–({bbox.x1:.0f},{bbox.y1:.0f})")

    # Renderizar e inyectar por cada espacio
    for index, label in enumerate(roman_series, start=1):
        marker_xy = chosen.get(label)
        if marker_xy is None:
            continue
        code = f"{sector_prefix}-R{index:02d}"
        conjunto = conjunto_map.get(code, "—")
        output_path = locator_dir / f"{code}_LOCATOR.png"
        render_locator(page, bbox, marker_xy, label, conjunto, output_path)

        ficha_path = sector_dir / f"{code}_ESPACIO_{label}.md"
        inject_locator_into_ficha(ficha_path, label, index, sector_prefix, plano)
        print(f"  OK {code} ({label}, conjunto {conjunto})")


def main() -> None:
    process_sector(
        pdf_path=PDF_PP07,
        roman_series=ROMAN_SERIES_SI,
        pattern=ROMAN_PATTERN_SI,
        manual_centers=MANUAL_CENTERS_PP07,
        sector_dir=SECTOR_I_DIR,
        locator_dir=LOCATOR_I_DIR,
        sector_prefix="SI",
        plano="PP07",
        conjunto_map=CONJUNTO_SI,
    )
    process_sector(
        pdf_path=PDF_PP09,
        roman_series=ROMAN_SERIES_SII,
        pattern=ROMAN_PATTERN_SII,
        manual_centers=MANUAL_CENTERS_PP09,
        sector_dir=SECTOR_II_DIR,
        locator_dir=LOCATOR_II_DIR,
        sector_prefix="SII",
        plano="PP09",
        conjunto_map=CONJUNTO_SII,
    )
    print("\nCompletado.")


if __name__ == "__main__":
    main()
