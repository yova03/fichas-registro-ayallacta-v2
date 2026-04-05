from __future__ import annotations

import io
import re
from pathlib import Path

import fitz
from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parents[2]
SECTOR_DIR = ROOT / "FICHAS_REGISTRO" / "SECTOR_I"
OUT_DIR = SECTOR_DIR / "CAPTURAS_PP07"
PDF_PATH = (
    ROOT
    / "Nueva carpeta"
    / "PP-07 - PLANO DEL AREA DE ESTUDIO SECTOR I DISTRIBUCION DE ESPACIOS.pdf"
)

ROMAN_SERIES = [
    "I",
    "II",
    "III",
    "IV",
    "V",
    "VI",
    "VII",
    "VIII",
    "IX",
    "X",
    "XI",
    "XII",
    "XIII",
    "XIV",
    "XV",
    "XVI",
    "XVII",
    "XVIII",
    "XIX",
    "XX",
    "XXI",
    "XXII",
    "XXIII",
    "XXIV",
    "XXV",
    "XXVI",
    "XXVII",
    "XXVIII",
    "XXIX",
]

ROMAN_PATTERN = re.compile(
    r"^(?:I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII|XIII|XIV|XV|XVI|XVII|XVIII|XIX|XX|"
    r"XXI|XXII|XXIII|XXIV|XXV|XXVI|XXVII|XXVIII|XXIX)$"
)

DEFAULT_SIZE = (200.0, 180.0)
SPECIAL_SIZES: dict[str, tuple[float, float]] = {
    "I": (240.0, 210.0),
    "VII": (220.0, 190.0),
    "XIV": (260.0, 170.0),
    "XV": (220.0, 170.0),
    "XVIII": (240.0, 170.0),
    "XIX": (240.0, 170.0),
    "XXII": (240.0, 180.0),
    "XXIII": (260.0, 180.0),
    "XXIV": (220.0, 180.0),
    "XXV": (240.0, 170.0),
    "XXVI": (220.0, 170.0),
    "XXVII": (220.0, 180.0),
    "XXVIII": (220.0, 180.0),
    "XXIX": (240.0, 170.0),
}

# The PDF text layer repeats "VII" over several nearby bubbles.
# This center matches the actual VII bubble on the PP-07 sheet.
MANUAL_CENTERS = {
    "VII": (1350.3, 1376.3),
}


def extract_rotated_label_boxes(page: fitz.Page) -> dict[str, list[fitz.Rect]]:
    labels: dict[str, list[fitz.Rect]] = {}
    text = page.get_text("dict")
    for block in text["blocks"]:
        for line in block.get("lines", []):
            for span in line.get("spans", []):
                label = span["text"].strip()
                if not ROMAN_PATTERN.match(label):
                    continue
                rect = fitz.Rect(span["bbox"]) * page.rotation_matrix
                labels.setdefault(label, []).append(rect)
    return labels


def choose_label_rect(label: str, candidates: list[fitz.Rect]) -> fitz.Rect:
    if len(candidates) == 1:
        return candidates[0]

    if label == "VII":
        raise ValueError("VII should use MANUAL_CENTERS instead of extracted spans")

    return sorted(candidates, key=lambda rect: (rect.y0, rect.x0))[0]


def make_clip(center_x: float, center_y: float, label: str, page_rect: fitz.Rect) -> fitz.Rect:
    width, height = SPECIAL_SIZES.get(label, DEFAULT_SIZE)
    clip = fitz.Rect(
        center_x - width / 2,
        center_y - height / 2,
        center_x + width / 2,
        center_y + height / 2,
    )

    if clip.x0 < 0:
        clip = fitz.Rect(0, clip.y0, width, clip.y1)
    if clip.y0 < 0:
        clip = fitz.Rect(clip.x0, 0, clip.x1, height)
    if clip.x1 > page_rect.width:
        clip = fitz.Rect(page_rect.width - width, clip.y0, page_rect.width, clip.y1)
    if clip.y1 > page_rect.height:
        clip = fitz.Rect(clip.x0, page_rect.height - height, clip.x1, page_rect.height)
    return clip


def render_capture(
    page: fitz.Page,
    label: str,
    target_rect: fitz.Rect | None,
    target_center: tuple[float, float] | None,
    output_path: Path,
) -> None:
    if target_rect is not None:
        center_x = (target_rect.x0 + target_rect.x1) / 2
        center_y = (target_rect.y0 + target_rect.y1) / 2
    else:
        assert target_center is not None
        center_x, center_y = target_center

    clip = make_clip(center_x, center_y, label, page.rect)
    scale = 4
    pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), clip=clip, alpha=False)
    image = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")

    draw = ImageDraw.Draw(image)
    rel_x = (center_x - clip.x0) * scale
    rel_y = (center_y - clip.y0) * scale
    radius = 18
    draw.ellipse(
        (rel_x - radius, rel_y - radius, rel_x + radius, rel_y + radius),
        outline="red",
        width=4,
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(output_path)


def capture_block(label: str, index: int) -> str:
    caption = (
        "Captura contextual tomada de PP-07. El circulo rojo marca la referencia "
        "utilizada para esta ficha."
    )
    if label == "VII":
        caption = (
            "Captura contextual tomada de PP-07. El circulo rojo marca la posicion "
            "adoptada para VII; el PDF repite esta etiqueta en varios puntos de la "
            "misma alineacion, por lo que se fijo manualmente la burbuja legible "
            "correspondiente al espacio."
        )
    return (
        "### Captura Contextual del Plano\n\n"
        "<!-- CAPTURA_PP07_START -->\n"
        f"![Captura contextual del Espacio {label} en PP-07](CAPTURAS_PP07/SI-R{index:02d}_PP07.png)\n\n"
        f"*{caption}*\n"
        "<!-- CAPTURA_PP07_END -->\n\n"
    )


def inject_capture_into_ficha(path: Path, label: str, index: int) -> None:
    content = path.read_text(encoding="utf-8")
    block = capture_block(label, index)
    start_marker = "<!-- CAPTURA_PP07_START -->"
    end_marker = "<!-- CAPTURA_PP07_END -->"

    if start_marker in content and end_marker in content:
        start = content.index("### Captura Contextual del Plano")
        end = content.index(end_marker) + len(end_marker)
        while end < len(content) and content[end] in "\r\n":
            end += 1
        content = content[:start] + block + content[end:]
    else:
        anchor = re.search(r"^## 4\..*$", content, flags=re.MULTILINE)
        if anchor is None:
            raise ValueError(f"No se encontro el encabezado de insercion en {path}")
        content = content[: anchor.start()] + block + content[anchor.start() :]

    path.write_text(content, encoding="utf-8")


def main() -> None:
    doc = fitz.open(PDF_PATH)
    page = doc[0]
    label_boxes = extract_rotated_label_boxes(page)

    chosen: dict[str, fitz.Rect] = {}
    for label, boxes in label_boxes.items():
        if label in MANUAL_CENTERS:
            continue
        chosen[label] = choose_label_rect(label, boxes)

    for index, label in enumerate(ROMAN_SERIES, start=1):
        output_path = OUT_DIR / f"SI-R{index:02d}_PP07.png"
        target_rect = chosen.get(label)
        target_center = MANUAL_CENTERS.get(label)
        render_capture(page, label, target_rect, target_center, output_path)

        ficha_path = SECTOR_DIR / f"SI-R{index:02d}_ESPACIO_{label}.md"
        inject_capture_into_ficha(ficha_path, label, index)


if __name__ == "__main__":
    main()
