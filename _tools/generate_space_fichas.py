from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
FICHAS = ROOT / "FICHAS_REGISTRO"


def to_roman(number: int) -> str:
    values = [
        (1000, "M"),
        (900, "CM"),
        (500, "D"),
        (400, "CD"),
        (100, "C"),
        (90, "XC"),
        (50, "L"),
        (40, "XL"),
        (10, "X"),
        (9, "IX"),
        (5, "V"),
        (4, "IV"),
        (1, "I"),
    ]
    result: list[str] = []
    remainder = number
    for value, symbol in values:
        while remainder >= value:
            result.append(symbol)
            remainder -= value
    return "".join(result)


def prev_next_label(index: int, total: int) -> tuple[str, str]:
    prev_label = to_roman(index - 1) if index > 1 else "No aplica"
    next_label = to_roman(index + 1) if index < total else "No aplica"
    return prev_label, next_label


def build_space_file(
    *,
    folder: Path,
    code_prefix: str,
    sector_code: str,
    sector_label: str,
    site_position: str,
    sector_character: str,
    distribution_plan: str,
    base_plan: str,
    total_spaces: int,
    series_note: str,
    base_units_note: str,
) -> None:
    folder.mkdir(parents=True, exist_ok=True)

    for index in range(1, total_spaces + 1):
        roman = to_roman(index)
        code = f"{code_prefix}-R{index:02d}"
        prev_label, next_label = prev_next_label(index, total_spaces)
        file_path = folder / f"{code}_ESPACIO_{roman}.md"
        content = f"""# FICHA DE REGISTRO — ESPACIO
## S.A. Ayallacta | {sector_label} | Espacio {roman}

---

```
┌─────────────────────────────────────────────────────────────────┐
│  FICHA DE ESPACIO                              CÓDIGO: {code:<8}│
│  Sector: {sector_code:<3}        Espacio romano: {roman:<12}Lámina: {distribution_plan:<5} │
│  Serie: DISTRIBUCIÓN DE ESPACIOS               Escala: 1:500   │
└─────────────────────────────────────────────────────────────────┘
```

---

## 1. IDENTIFICACIÓN

| Campo | Dato |
|---|---|
| **Código de ficha** | {code} |
| **Denominación provisional** | Espacio {roman} |
| **Numeración romana en plano** | {roman} |
| **Correlativo interno** | {index:02d} de {total_spaces} |
| **Sector** | {sector_label} |
| **Planos de referencia** | {base_plan} (base), {distribution_plan} (distribución) |
| **Estado de la ficha** | Base planimétrica generada desde la lámina {distribution_plan} |

---

## 2. CONTEXTO DE REFERENCIA

| Campo | Dato |
|---|---|
| **Posición del sector en el sitio** | {site_position} |
| **Carácter arquitectónico del sector** | {sector_character} |
| **Serie base asociada** | {base_units_note} |
| **Fuente de identificación** | Numeración romana visible en {distribution_plan} |

**Nota de serie:** {series_note}

---

## 3. LOCALIZACIÓN Y ASOCIACIÓN

| Campo | Dato |
|---|---|
| **Ubicación relativa dentro del sector** | Por precisar en lectura fina del plano y verificación de campo |
| **Estructura / recinto asociado** | Por definir |
| **Coordenadas aproximadas** | Por levantar en campo |
| **Cota aproximada** | Por levantar en campo |
| **Relación con otras unidades** | Por registrar |

**Secuencia de registro:**
- Espacio anterior en la serie: {prev_label}
- Espacio siguiente en la serie: {next_label}
- Esta secuencia es **correlativa**, no necesariamente de adyacencia espacial.

---

## 4. REGISTRO ARQUITECTÓNICO DE CAMPO

| Variable | Registro |
|---|---|
| **Forma en planta** | Por registrar |
| **Dimensiones aproximadas** | Por registrar |
| **Orientación** | Por registrar |
| **Tipo de cerramiento** | Por registrar |
| **Acceso / vano** | Por registrar |
| **Material visible** | Por registrar |
| **Técnica constructiva** | Por registrar |
| **Relación con piso / nivel** | Por registrar |

---

## 5. CONSERVACIÓN Y EVIDENCIAS

| Variable | Registro |
|---|---|
| **Estado de conservación** | Por registrar |
| **Alteraciones antrópicas** | Por registrar |
| **Alteraciones naturales** | Por registrar |
| **Material superficial asociado** | Por registrar |
| **Vegetación / cobertura** | Por registrar |
| **Riesgo actual** | Por registrar |

---

## 6. INTERPRETACIÓN PRELIMINAR

La presente ficha documenta la existencia del **Espacio {roman}** como unidad numerada en la lámina **{distribution_plan}**. La caracterización morfológica y funcional específica debe completarse mediante correlación con la planta base **{base_plan}** y verificación directa en campo.

**Hipótesis inicial de trabajo:** Unidad espacial registrada dentro del sistema arquitectónico del {sector_label}, pendiente de definición tipológica.

---

## 7. OBSERVACIONES

- Ficha generada automáticamente a partir de la secuencia romana visible en el plano {distribution_plan}.
- No se asigna una función específica sin contraste planimétrico detallado y observación directa.
- Conviene completar esta ficha junto con registro fotográfico, croquis manual y asociación estratigráfica cuando corresponda.

---

## 8. CONTROL DE REGISTRO

| Ítem | Estado |
|---|---|
| **Croquis manual** | [ ] |
| **Fotografía general** | [ ] |
| **Fotografía de detalle** | [ ] |
| **Medidas básicas** | [ ] |
| **Orientación** | [ ] |
| **Descripción arquitectónica** | [ ] |
| **Interpretación funcional** | [ ] |

---

*Ficha generada: Abril 2026 | Fuente: {distribution_plan}*
"""
        file_path.write_text(content, encoding="utf-8")


def main() -> None:
    build_space_file(
        folder=FICHAS / "SECTOR_I",
        code_prefix="SI",
        sector_code="I",
        sector_label="Sector I",
        site_position="Zona norte-noroeste del S.A. Ayallacta",
        sector_character="Predominio de arquitectura lineal, arcos y complejo radial",
        distribution_plan="PP-07",
        base_plan="PP-06",
        total_spaces=29,
        series_note=(
            "La serie romana de PP-07 registra espacios individuales dentro del Sector I. "
            "Debe correlacionarse con las estructuras E-06 a E-16 ya descritas en las fichas "
            "estructurales del mismo sector."
        ),
        base_units_note="Estructuras E-06 a E-16 del Sector I",
    )
    build_space_file(
        folder=FICHAS / "SECTOR_II",
        code_prefix="SII",
        sector_code="II",
        sector_label="Sector II",
        site_position="Zona sur-central del S.A. Ayallacta",
        sector_character="Mayor densidad de arquitectura formal y recintos asociados",
        distribution_plan="PP-09",
        base_plan="PP-08",
        total_spaces=35,
        series_note=(
            "La serie romana de PP-09 amplía el detalle interno del Sector II. "
            "Debe relacionarse con las 10 unidades base observables en PP-08 para precisar "
            "asociaciones entre recintos, accesos y agrupaciones arquitectónicas."
        ),
        base_units_note="Unidades base 01–10 visibles en PP-08",
    )


if __name__ == "__main__":
    main()
