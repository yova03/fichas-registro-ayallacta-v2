# Fichas de Registro Arqueológico — S.A. Ayallacta

Sistema de registro arqueológico del **Sitio Arqueológico Ayallacta, Cerro Collquemarca** (Acopia, Acomayo, Cusco), correspondiente al **Periodo Intermedio Tardío**.

Tesis de pregrado en Arqueología — UNSAAC, 2025.

---

## 1. Estructura del repositorio

```
fichas-registro-ayallacta/
├── README.md                                        ← este archivo
├── 00_INDICE_GENERAL.md                             ← índice y resumen cuantitativo
├── 01_INVENTARIO_PLANOS.md                          ← inventario de 9 láminas (PU/PP)
├── 02_FICHA_SITIO_SA_AYALLACTA.md                   ← ficha general del sitio
├── 03_GLOSARIO_TIPOLOGICO.md                        ← definiciones morfológicas formales
├── 04_MATRIZ_CORRELACION_ESTRUCTURAS_ESPACIOS.md    ← mapeo estructuras ↔ espacios
├── 05_ANALISIS_COMPARATIVO_SECTORES.md              ← contraste cuantitativo SI vs SII
│
├── Nueva carpeta/                                   ← PDFs fuente (9 planos)
│
├── SECTOR_I/
│   ├── SI-00_SECTOR_I_GENERAL.md                    ← ficha sectorial
│   ├── SI-M01_MATRIZ_ATRIBUCION_ESPACIOS_PP07.md    ← matriz morfológica
│   ├── SI-E01..SI-E09_*.md                          ← 9 fichas estructurales
│   ├── SI-R01..SI-R29_*.md                          ← 29 fichas de espacios
│   ├── CAPTURAS_PP07/                               ← 29 PNG de detalle
│   └── LOCATORES_PP07/                              ← 29 PNG de ubicación general
│
├── SECTOR_II/
│   ├── SII-00_SECTOR_II_GENERAL.md
│   ├── SII-M01_MATRIZ_ATRIBUCION_ESPACIOS_PP09.md
│   ├── SII-R01..SII-R35_*.md                        ← 35 fichas de espacios
│   ├── CAPTURAS_PP09/                               ← 35 PNG de detalle
│   └── LOCATORES_PP09/                              ← 35 PNG de ubicación general
│
└── _tools/
    ├── fill_fichas_morfologia.py                    ← completa las 64 fichas R
    ├── generate_locator_maps.py                     ← genera locator maps
    ├── generate_centroids.py                        ← extrae centroides UTM
    ├── generate_sector_i_captures.py                ← captura de detalle PP-07
    └── generate_sector_ii_captures.py               ← captura de detalle PP-09
```

---

## 2. Resumen cuantitativo

| Componente | Cantidad |
|---|---|
| Planos analizados (láminas PU + PP) | 9 |
| Sectores documentados | 2 |
| Fichas estructurales Sector I (SI-E) | 9 |
| Fichas de espacios Sector I (SI-R) | 29 |
| Fichas de espacios Sector II (SII-R) | 35 |
| Fichas sectoriales (SI-00, SII-00) | 2 |
| Matrices de atribución morfológica | 2 |
| Documentos analíticos complementarios | 3 |
| Ficha general del sitio | 1 |
| **Total documentos de registro** | **81** |
| Imágenes de apoyo (PNG) | 128 |

---

## 3. Series de registro

| Serie | Rango | Plano base |
|---|---|---|
| Estructuras del Sector I | SI-E01 a SI-E09 | PP-06 / PP-07 |
| Espacios del Sector I | SI-R01 a SI-R29 | PP-07 |
| Espacios del Sector II | SII-R01 a SII-R35 | PP-09 |

**Total de unidades documentadas:** 9 estructuras + 64 espacios = 73 unidades arquitectónicas.

---

## 4. Estado de completitud de las fichas

Cada ficha de espacio (`SI-R*` y `SII-R*`) contiene 7 secciones completas:

1. **Identificación** (código, numeración, correlativo)
2. **Contexto de referencia** (sector, carácter arquitectónico)
3. **Localización y asociación** (coordenadas UTM, conjunto asociado, cota)
4. **Registro arquitectónico de campo** (forma, dimensiones, cerramiento, muros visibles)
5. **Conservación y evidencias** (estado, alteraciones, vegetación, riesgo)
6. **Interpretación preliminar** (lectura morfológica, hipótesis, nivel de certeza)
7. **Observaciones**

Cada ficha incluye además:
- Croquis de ubicación general (vista del sector completo con marcador rojo).
- Captura contextual del plano (zoom de detalle con círculo rojo).

---

## 5. Historial de actualizaciones

### Versión 1.0 — Registro inicial (Nov 2025)
- Estructura base: 9 fichas SI-E, 29 fichas SI-R, 35 fichas SII-R, fichas sectoriales y de sitio.
- Matriz SII-M01 con atribución morfológica del Sector II.
- Capturas contextuales de detalle (PP-07 y PP-09).

### Versión 2.0 — Completitud analítica (Abr 2026)
- **Matriz SI-M01 creada** con atribución morfológica de los 29 espacios del Sector I.
- **Las 64 fichas de espacios completadas** al 100% con datos morfológicos (eliminados todos los campos "Por registrar").
- **Locator maps generados** para las 64 fichas (croquis de ubicación general con marcador rojo, flecha desde esquina, número romano y rótulo del conjunto).
- **Inconsistencias corregidas:** `PP-01→PU-01`, título del asesor unificado, ortografía "círculo" con tilde en las 29 fichas SI-R.
- **Anglicismos reemplazados:** `cluster→conjunto de recintos`, `hatching→achurado`.
- **Sección 8 (CONTROL DE REGISTRO) eliminada** de las 64 fichas (checkboxes vacíos no aportaban al análisis).
- **Observación 1 de sección 7 reformulada** en voz académica.
- **3 documentos analíticos creados:**
  - `03_GLOSARIO_TIPOLOGICO.md` (definiciones formales de categorías morfológicas).
  - `04_MATRIZ_CORRELACION_ESTRUCTURAS_ESPACIOS.md` (mapeo E-XX ↔ romanos, conjuntos A–J ↔ romanos).
  - `05_ANALISIS_COMPARATIVO_SECTORES.md` (contraste cuantitativo intersectorial).

---

## 6. Herramientas de generación (`_tools/`)

### `fill_fichas_morfologia.py`
Completa las secciones 3, 4, 5 y 6 de las 64 fichas de espacios a partir de los diccionarios `SECTOR_I` y `SECTOR_II` (que reflejan las matrices de atribución). También elimina la sección 8 y normaliza las observaciones. **Es el punto de verdad** para la morfología de los espacios.

```bash
python3 _tools/fill_fichas_morfologia.py
```

### `generate_locator_maps.py`
Genera los 64 croquis de ubicación general a partir de los planos PP-07 y PP-09. Cada imagen incluye:
- Plano sectorial completo.
- Marcador rojo sobre la posición del espacio.
- Número romano en caja con contorno rojo.
- Flecha negra desde esquina superior izquierda.
- Rótulo del conjunto arquitectónico asociado.

Inyecta automáticamente el bloque de imagen en cada ficha antes del bloque de captura de detalle.

```bash
python3 _tools/generate_locator_maps.py
```

### `generate_sector_i_captures.py` / `generate_sector_ii_captures.py`
Generan las capturas contextuales de detalle (zoom con círculo rojo) a partir de los planos PP-07 y PP-09.

### `generate_centroids.py`
Extrae centroides UTM (WGS 84 19L) de cada espacio a partir de la grilla del plano y los inyecta en la sección 3 de cada ficha.

**Dependencias comunes:** `PyMuPDF (fitz)` y `Pillow (PIL)`.

---

## 7. Verificaciones pendientes en campo

Las siguientes atribuciones son producto de **lectura planimétrica conservadora** y deben contrastarse con trabajo de campo:

- **Coordenadas UTM** de cada espacio (por verificar con EXIF de fotografías).
- **Cotas msnm** específicas por espacio (actualmente rango genérico).
- **Dimensiones** de recintos (actualmente aproximadas, por medir en campo).
- **Altura y espesor** real de muros.
- **Acceso / vano** de cada recinto.
- **Función específica** de cada unidad (residencial, almacenamiento, corral, etc.).
- **Estado de conservación** y alteraciones concretas.

---

## 8. Referencias documentales clave

- `01_INVENTARIO_PLANOS.md`: listado de las 9 láminas (PU-01 a PP-09) con descripciones.
- `03_GLOSARIO_TIPOLOGICO.md`: terminología formal para el capítulo de resultados.
- `04_MATRIZ_CORRELACION_ESTRUCTURAS_ESPACIOS.md`: vincula las dos series de numeración del sitio.
- `05_ANALISIS_COMPARATIVO_SECTORES.md`: evidencia cuantitativa para el análisis comparativo.

---

## 9. Equipo de investigación

- **Asesor:** Mgt. Wilber Bolívar Yapura
- **Bach.** Darif Yovani Cabrera Huaycachea
- **Bach.** Eliana Sulca Villasante
- **Institución:** Universidad Nacional de San Antonio Abad del Cusco — Escuela Profesional de Arqueología
- **Datum:** WGS 84 UTM 19L
- **Escala de trabajo:** 1:500

---

*Actualizado: Abril 2026 | Sistema de fichas en formato Markdown exportable a Word*
