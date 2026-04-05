#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Completa las secciones 4 (Registro arquitectónico), 5 (Conservación)
e Interpretación de las fichas SI-R01–SI-R29 y SII-R01–SII-R35 a partir
de las matrices de atribución morfológica SI-M01 y SII-M01.

Uso: python fill_fichas_morfologia.py
"""

import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

# -----------------------------------------------------------------------------
# DATOS SECTOR I (desde SI-M01)
# -----------------------------------------------------------------------------
# Estructura: código -> dict con campos morfológicos y funcionales.
SECTOR_I = {
    "SI-R01": {
        "romano": "I",
        "forma": "Subrectangular pequeña",
        "config": "Recinto cerrado del conjunto de recintos sur-central",
        "dimensiones": "~7 × 6 m (aprox.)",
        "orientacion": "Eje mayor N–S aprox.",
        "cerramiento": "Cerrado, 4 lados",
        "acceso": "No identificable a escala 1:500",
        "material": "Mampostería de piedra local (por confirmar en campo)",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Nivel interior probablemente al ras del terreno",
        "muro_principal": "8–10 m",
        "conjunto": "A (conjunto subrectangular sur-central)",
        "estructura_e": "E-06 / E-07",
        "confianza": "alta",
        "obs_conjunto": "Recinto interior del conjunto de recintos sur-central, planta bien legible en PP-07.",
        "conservacion": "Contorno de muros continuo en planta; conservación aparente buena",
        "alteraciones_antropicas": "Sin evidencia visible en plano de intervención moderna",
        "alteraciones_naturales": "Exposición a erosión pluvial por ubicación en ladera",
        "material_superficial": "Piedra local dispersa probable (por verificar)",
        "vegetacion": "Probable pastizal de puna (ichu)",
        "riesgo": "Erosión natural; tránsito pastoril eventual",
        "hipotesis": "Recinto residencial o de almacenamiento dentro del conjunto de recintos sur-central del Sector I. La agrupación con espacios II–VIII sugiere función doméstica o de acopio colectivo.",
        "certeza": "Media",
    },
    "SI-R02": {
        "romano": "II",
        "forma": "Subrectangular pequeña",
        "config": "Recinto cerrado del conjunto de recintos sur-central",
        "dimensiones": "~6 × 5 m (aprox.)",
        "orientacion": "Eje mayor N–S aprox.",
        "cerramiento": "Cerrado, 4 lados",
        "acceso": "No identificable a escala 1:500",
        "material": "Mampostería de piedra local (por confirmar en campo)",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Nivel interior probablemente al ras del terreno",
        "muro_principal": "7–9 m",
        "conjunto": "A (conjunto subrectangular sur-central)",
        "estructura_e": "E-06 / E-07",
        "confianza": "alta",
        "obs_conjunto": "Cámara adyacente al espacio I dentro del mismo conjunto de recintos.",
        "conservacion": "Contorno de muros continuo; conservación aparente buena",
        "alteraciones_antropicas": "Sin evidencia visible en plano",
        "alteraciones_naturales": "Erosión pluvial probable",
        "material_superficial": "Piedra local dispersa probable",
        "vegetacion": "Pastizal de puna probable",
        "riesgo": "Erosión natural",
        "hipotesis": "Cámara menor adosada al espacio I. Posible función doméstica o de servicio (almacenamiento, cocina) dentro de la unidad mayor.",
        "certeza": "Media",
    },
    "SI-R03": {
        "romano": "III",
        "forma": "Subrectangular",
        "config": "Recinto cerrado del conjunto de recintos sur-central",
        "dimensiones": "~8 × 6 m (aprox.)",
        "orientacion": "Eje mayor NNE–SSO",
        "cerramiento": "Cerrado, 4 lados",
        "acceso": "No identificable a escala 1:500",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Nivel interior al ras del terreno",
        "muro_principal": "9–11 m",
        "conjunto": "A (conjunto subrectangular sur-central)",
        "estructura_e": "E-06 / E-07",
        "confianza": "alta",
        "obs_conjunto": "Recinto intermedio del conjunto de recintos, claramente delimitado en PP-07.",
        "conservacion": "Muros visibles en planta, contorno continuo",
        "alteraciones_antropicas": "Sin evidencia en plano",
        "alteraciones_naturales": "Erosión natural moderada probable",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión natural",
        "hipotesis": "Recinto intermedio del conjunto de recintos, probable función habitacional o de almacenamiento dentro de la agrupación sur-central.",
        "certeza": "Media",
    },
    "SI-R04": {
        "romano": "IV",
        "forma": "Subrectangular",
        "config": "Recinto cerrado del conjunto de recintos sur-central",
        "dimensiones": "~9 × 7 m (aprox.)",
        "orientacion": "Eje mayor NNE–SSO",
        "cerramiento": "Cerrado, 4 lados",
        "acceso": "No identificable a escala 1:500",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Nivel interior al ras del terreno",
        "muro_principal": "10–12 m",
        "conjunto": "A (conjunto subrectangular sur-central)",
        "estructura_e": "E-06 / E-07",
        "confianza": "alta",
        "obs_conjunto": "Recinto superior del conjunto de recintos sur-central.",
        "conservacion": "Contorno continuo; conservación aparente buena",
        "alteraciones_antropicas": "Sin evidencia en plano",
        "alteraciones_naturales": "Erosión pluvial moderada probable",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión natural",
        "hipotesis": "Recinto superior del conjunto de recintos, posiblemente el de mayor superficie relativa del grupo. Probable función doméstica principal.",
        "certeza": "Media",
    },
    "SI-R05": {
        "romano": "V",
        "forma": "Subrectangular irregular",
        "config": "Recinto cerrado del conjunto de recintos sur-central",
        "dimensiones": "~8 × 6 m (aprox.)",
        "orientacion": "Eje mayor N–S",
        "cerramiento": "Cerrado, 4 lados",
        "acceso": "No identificable a escala 1:500",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Nivel interior al ras del terreno",
        "muro_principal": "9–11 m",
        "conjunto": "A (conjunto subrectangular sur-central)",
        "estructura_e": "E-06 / E-07",
        "confianza": "alta",
        "obs_conjunto": "Cámara del flanco oriental del conjunto de recintos.",
        "conservacion": "Muros continuos en planta; conservación aparente buena",
        "alteraciones_antropicas": "Sin evidencia en plano",
        "alteraciones_naturales": "Erosión pluvial moderada",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión natural",
        "hipotesis": "Cámara del flanco oriental del conjunto de recintos. Función doméstica o de servicio probable.",
        "certeza": "Media",
    },
    "SI-R06": {
        "romano": "VI",
        "forma": "Subrectangular",
        "config": "Recinto cerrado del conjunto de recintos sur-central",
        "dimensiones": "~7 × 6 m (aprox.)",
        "orientacion": "Eje mayor N–S",
        "cerramiento": "Cerrado, 4 lados",
        "acceso": "No identificable a escala 1:500",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Nivel interior al ras del terreno",
        "muro_principal": "8–10 m",
        "conjunto": "A (conjunto subrectangular sur-central)",
        "estructura_e": "E-06 / E-07",
        "confianza": "alta",
        "obs_conjunto": "Recinto central del conjunto de recintos, con muros continuos.",
        "conservacion": "Contorno continuo en planta",
        "alteraciones_antropicas": "Sin evidencia en plano",
        "alteraciones_naturales": "Erosión pluvial moderada",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión natural",
        "hipotesis": "Recinto central del conjunto de recintos. Posible función habitacional.",
        "certeza": "Media",
    },
    "SI-R07": {
        "romano": "VII",
        "forma": "Irregular angosta",
        "config": "Pasaje o espacio de articulación",
        "dimensiones": "~5 × 3 m (aprox.)",
        "orientacion": "Eje mayor E–O",
        "cerramiento": "Semiabierto, 2–3 lados",
        "acceso": "Probable conexión entre cámaras adyacentes",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Nivel al ras del terreno",
        "muro_principal": "5–7 m",
        "conjunto": "A (conjunto subrectangular sur-central)",
        "estructura_e": "E-06 / E-07",
        "confianza": "media",
        "obs_conjunto": "Espacio de conexión en el borde occidental del conjunto de recintos.",
        "conservacion": "Muros parcialmente legibles; espacio angosto",
        "alteraciones_antropicas": "Sin evidencia en plano",
        "alteraciones_naturales": "Erosión natural moderada",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión natural",
        "hipotesis": "Pasaje o vano de articulación entre cámaras del conjunto de recintos. Posible función circulatoria interna.",
        "certeza": "Media-baja",
    },
    "SI-R08": {
        "romano": "VIII",
        "forma": "Subrectangular alargada",
        "config": "Recinto de transición entre conjunto de recintos y complejo radial",
        "dimensiones": "~11 × 5 m (aprox.)",
        "orientacion": "Eje mayor E–O con leve curvatura",
        "cerramiento": "Cerrado, 4 lados",
        "acceso": "No identificable a escala 1:500",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Nivel al ras del terreno",
        "muro_principal": "12–14 m",
        "conjunto": "A / B (transición conjunto de recintos–complejo radial)",
        "estructura_e": "E-07 / E-08",
        "confianza": "alta",
        "obs_conjunto": "Recinto alargado de transición entre el conjunto de recintos sur y la base del complejo radial.",
        "conservacion": "Contorno legible; conservación aparente buena",
        "alteraciones_antropicas": "Sin evidencia en plano",
        "alteraciones_naturales": "Erosión pluvial moderada",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión natural",
        "hipotesis": "Recinto de enlace entre el conjunto habitacional y el complejo radial. Posible función de control o distribución espacial.",
        "certeza": "Media",
    },
    "SI-R09": {
        "romano": "IX",
        "forma": "Curvilínea alargada",
        "config": "Franja entre muros curvos concéntricos",
        "dimensiones": "Franja ~6 × 35 m (aprox.)",
        "orientacion": "Curva NE–SO (concéntrica)",
        "cerramiento": "Abierto, entre 2 muros curvos paralelos",
        "acceso": "Apertura en los extremos del arco",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Se adapta a la pendiente del cerro",
        "muro_principal": "30–40 m",
        "conjunto": "B (complejo radial E-08/E-09)",
        "estructura_e": "E-08 / E-09",
        "confianza": "alta",
        "obs_conjunto": "Espacio inferior del abanico, entre dos arcos concéntricos.",
        "conservacion": "Arcos continuos y legibles en planta",
        "alteraciones_antropicas": "Sin evidencia en plano",
        "alteraciones_naturales": "Erosión por escorrentía entre muros",
        "material_superficial": "Piedra local dispersa entre arcos",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión diferencial por pendiente",
        "hipotesis": "Franja del abanico radial: posible terraza pastoril, andén o corral escalonado (discusión abierta en SI-E03).",
        "certeza": "Media",
    },
    "SI-R10": {
        "romano": "X",
        "forma": "Curvilínea alargada",
        "config": "Franja entre muros curvos concéntricos",
        "dimensiones": "Franja ~5 × 38 m (aprox.)",
        "orientacion": "Curva NE–SO",
        "cerramiento": "Abierto, entre 2 muros curvos paralelos",
        "acceso": "Extremos abiertos del arco",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Adaptada a pendiente",
        "muro_principal": "35–45 m",
        "conjunto": "B (complejo radial E-08/E-09)",
        "estructura_e": "E-08 / E-09",
        "confianza": "alta",
        "obs_conjunto": "Franja intermedia del abanico radial, entre arcos concéntricos.",
        "conservacion": "Arcos continuos y legibles",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Erosión de escorrentía probable",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión diferencial por pendiente",
        "hipotesis": "Franja intermedia del complejo radial. Probable uso pastoril (corral escalonado) o agrícola (andén).",
        "certeza": "Media",
    },
    "SI-R11": {
        "romano": "XI",
        "forma": "Curvilínea alargada",
        "config": "Franja entre muros curvos concéntricos",
        "dimensiones": "Franja ~5 × 42 m (aprox.)",
        "orientacion": "Curva NE–SO",
        "cerramiento": "Abierto, entre 2 muros curvos paralelos",
        "acceso": "Extremos abiertos del arco",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Adaptada a pendiente",
        "muro_principal": "40–50 m",
        "conjunto": "B (complejo radial E-08/E-09)",
        "estructura_e": "E-08 / E-09",
        "confianza": "alta",
        "obs_conjunto": "Franja central del abanico, muros claramente visibles.",
        "conservacion": "Arcos continuos, legibilidad muy buena",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Erosión por escorrentía",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión diferencial por pendiente",
        "hipotesis": "Franja central del abanico radial. Posible terraza pastoril o andén escalonado.",
        "certeza": "Media",
    },
    "SI-R12": {
        "romano": "XII",
        "forma": "Irregular amplia",
        "config": "Espacio abierto delimitado",
        "dimensiones": "~20 × 15 m (aprox.)",
        "orientacion": "Abierto hacia el N y NE",
        "cerramiento": "Abierto, 1 muro curvo al N",
        "acceso": "Múltiples por los lados abiertos",
        "material": "Mampostería de piedra local (muro N)",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Sobre ladera norte del cerro",
        "muro_principal": "25–35 m",
        "conjunto": "B / C (abanico + zona abierta norte)",
        "estructura_e": "E-08/E-09 / E-10",
        "confianza": "media",
        "obs_conjunto": "Zona abierta al norte del abanico, próxima al muro lineal E-10.",
        "conservacion": "Muro norte legible; interior sin cerramientos adicionales",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Exposición a vientos de cima",
        "material_superficial": "Piedra local dispersa en borde norte",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión eólica",
        "hipotesis": "Zona abierta de transición entre el abanico radial y el muro lineal norte. Posible área de actividad o corral amplio.",
        "certeza": "Media-baja",
    },
    "SI-R13": {
        "romano": "XIII",
        "forma": "Curvilínea alargada",
        "config": "Franja entre muros curvos concéntricos",
        "dimensiones": "Franja ~6 × 40 m (aprox.)",
        "orientacion": "Curva NE–SO",
        "cerramiento": "Abierto, entre 2 muros curvos paralelos",
        "acceso": "Extremos abiertos del arco",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Adaptada a pendiente",
        "muro_principal": "40–50 m",
        "conjunto": "B (complejo radial E-08/E-09)",
        "estructura_e": "E-08 / E-09",
        "confianza": "alta",
        "obs_conjunto": "Franja del tramo alto del abanico radial.",
        "conservacion": "Arcos continuos y legibles",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Erosión por escorrentía",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión diferencial por pendiente",
        "hipotesis": "Franja del tramo alto del abanico. Probable terraza pastoril o andén.",
        "certeza": "Media",
    },
    "SI-R14": {
        "romano": "XIV",
        "forma": "Curvilínea alargada",
        "config": "Franja entre muros curvos concéntricos",
        "dimensiones": "Franja ~5 × 42 m (aprox.)",
        "orientacion": "Curva NE–SO",
        "cerramiento": "Abierto, entre 2 muros curvos paralelos",
        "acceso": "Extremos abiertos del arco",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Adaptada a pendiente",
        "muro_principal": "40–50 m",
        "conjunto": "B (complejo radial E-08/E-09)",
        "estructura_e": "E-08 / E-09",
        "confianza": "alta",
        "obs_conjunto": "Franja superior del abanico, paralela a XIII.",
        "conservacion": "Arcos continuos y legibles",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Erosión por escorrentía",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión diferencial por pendiente",
        "hipotesis": "Franja superior del abanico radial. Probable uso pastoril o agrícola.",
        "certeza": "Media",
    },
    "SI-R15": {
        "romano": "XV",
        "forma": "Curvilínea alargada",
        "config": "Franja entre muros curvos concéntricos",
        "dimensiones": "Franja ~5 × 38 m (aprox.)",
        "orientacion": "Curva NE–SO",
        "cerramiento": "Abierto, entre 2 muros curvos paralelos",
        "acceso": "Extremos abiertos del arco",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Adaptada a pendiente",
        "muro_principal": "35–45 m",
        "conjunto": "B (complejo radial E-08/E-09)",
        "estructura_e": "E-08 / E-09",
        "confianza": "alta",
        "obs_conjunto": "Franja interna del abanico, contorno muy legible.",
        "conservacion": "Arcos continuos y bien conservados",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Erosión por escorrentía",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión diferencial por pendiente",
        "hipotesis": "Franja interna del abanico. Probable terraza/corral escalonado.",
        "certeza": "Media",
    },
    "SI-R16": {
        "romano": "XVI",
        "forma": "Curvilínea alargada",
        "config": "Franja entre muros curvos concéntricos",
        "dimensiones": "Franja ~4 × 35 m (aprox.)",
        "orientacion": "Curva NE–SO",
        "cerramiento": "Abierto, entre 2 muros curvos paralelos",
        "acceso": "Extremos abiertos del arco",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Adaptada a pendiente",
        "muro_principal": "30–40 m",
        "conjunto": "B (complejo radial E-08/E-09)",
        "estructura_e": "E-08 / E-09",
        "confianza": "alta",
        "obs_conjunto": "Franja interior del abanico, próxima al eje convergente.",
        "conservacion": "Arcos continuos y legibles",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Erosión por escorrentía",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión diferencial por pendiente",
        "hipotesis": "Franja interior del abanico, más estrecha por cercanía al vértice. Probable uso pastoril.",
        "certeza": "Media",
    },
    "SI-R17": {
        "romano": "XVII",
        "forma": "Curvilínea-triangular",
        "config": "Ápice del abanico radial",
        "dimensiones": "~8 × 12 m (aprox.)",
        "orientacion": "Vértice hacia el N",
        "cerramiento": "Semiabierto, 2 muros curvos convergentes",
        "acceso": "Apertura hacia el sur (base del abanico)",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Plataforma superior del abanico",
        "muro_principal": "20–25 m",
        "conjunto": "B (complejo radial E-08/E-09)",
        "estructura_e": "E-08 / E-09",
        "confianza": "alta",
        "obs_conjunto": "Vértice norte del abanico, donde convergen los muros curvos.",
        "conservacion": "Convergencia de muros bien visible",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Exposición a viento y escorrentía",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión eólica e hídrica",
        "hipotesis": "Vértice o cabecera del abanico radial. Posible punto focal ceremonial o de control del conjunto radial.",
        "certeza": "Media",
    },
    "SI-R18": {
        "romano": "XVIII",
        "forma": "Puntual / no estimable",
        "config": "Elemento aislado en meseta norte",
        "dimensiones": "~3 × 3 m (aprox.)",
        "orientacion": "Indeterminada",
        "cerramiento": "Abierto, sin muros próximos",
        "acceso": "No aplica",
        "material": "Piedra local (probable)",
        "tecnica": "No identificable a escala 1:500",
        "relacion_piso": "Meseta norte del cerro",
        "muro_principal": "no estimable con seguridad",
        "conjunto": "C (zona abierta norte-central)",
        "estructura_e": "E-10 (muro lineal norte)",
        "confianza": "baja",
        "obs_conjunto": "Espacio aislado en meseta norte, sin recinto asociado.",
        "conservacion": "Sin evidencia de estructura en planta",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Exposición alta a viento de cima",
        "material_superficial": "Piedra local dispersa posible",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión eólica; tránsito pastoril",
        "hipotesis": "Elemento puntual aislado en la meseta norte. Posible hito, marcador, piedra apilada o resto de estructura perecedera.",
        "certeza": "Baja",
    },
    "SI-R19": {
        "romano": "XIX",
        "forma": "Subcircular irregular",
        "config": "Recinto amplio parcialmente cerrado",
        "dimensiones": "~12 × 10 m (aprox.)",
        "orientacion": "Eje mayor NE–SO",
        "cerramiento": "Semiabierto, 3 lados curvos",
        "acceso": "Apertura al O",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Sobre ladera este",
        "muro_principal": "18–22 m",
        "conjunto": "C (zona oriental)",
        "estructura_e": "E-07",
        "confianza": "media",
        "obs_conjunto": "Recinto oriental amplio delimitado por muro curvo continuo.",
        "conservacion": "Muro curvo legible; contorno parcial",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Erosión por escorrentía",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión diferencial",
        "hipotesis": "Recinto amplio de planta curvilínea. Posible corral o espacio de reunión asociado al flanco oriental (E-07).",
        "certeza": "Media-baja",
    },
    "SI-R20": {
        "romano": "XX",
        "forma": "Irregular pequeña",
        "config": "Anexo interior al recinto XIX",
        "dimensiones": "~5 × 4 m (aprox.)",
        "orientacion": "Adosado al recinto XIX",
        "cerramiento": "Semiabierto, 2–3 lados",
        "acceso": "Conexión interna con XIX",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Al ras del terreno",
        "muro_principal": "6–8 m",
        "conjunto": "C (zona oriental)",
        "estructura_e": "E-07",
        "confianza": "media",
        "obs_conjunto": "Pequeño anexo interior al recinto XIX.",
        "conservacion": "Muros parcialmente legibles",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Erosión moderada",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión natural",
        "hipotesis": "Anexo interior al recinto XIX. Posible espacio de servicio (depósito, corral menor).",
        "certeza": "Media-baja",
    },
    "SI-R21": {
        "romano": "XXI",
        "forma": "Irregular pequeña",
        "config": "Espacio parcialmente delimitado",
        "dimensiones": "~6 × 4 m (aprox.)",
        "orientacion": "Indeterminada",
        "cerramiento": "Semiabierto, 2 lados",
        "acceso": "Múltiples lados abiertos",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Al ras del terreno",
        "muro_principal": "7–9 m",
        "conjunto": "C (zona oriental)",
        "estructura_e": "E-07",
        "confianza": "media",
        "obs_conjunto": "Espacio al sur del recinto XIX, delimitación parcial.",
        "conservacion": "Muros parciales legibles",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Erosión moderada",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión natural",
        "hipotesis": "Espacio anexo al sur del recinto XIX. Posible área de actividad o almacenaje menor.",
        "certeza": "Baja",
    },
    "SI-R22": {
        "romano": "XXII",
        "forma": "Curvilínea-angular",
        "config": "Arco/corral pequeño (muro en gancho)",
        "dimensiones": "~5 × 4 m (aprox.)",
        "orientacion": "Gancho abierto al NO",
        "cerramiento": "Semiabierto, 1 muro curvo en gancho",
        "acceso": "Lado norte abierto",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Al ras del terreno",
        "muro_principal": "8–12 m",
        "conjunto": "C (zona oriental)",
        "estructura_e": "E-06",
        "confianza": "media",
        "obs_conjunto": "Muro curvo en forma de gancho (anzuelo); posible corralito.",
        "conservacion": "Muro gancho claramente visible en planta",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Erosión natural moderada",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión natural",
        "hipotesis": "Muro en gancho delimitando pequeño espacio. Probable corralito menor o abrigo.",
        "certeza": "Media",
    },
    "SI-R23": {
        "romano": "XXIII",
        "forma": "Puntual / no estimable",
        "config": "Elemento aislado",
        "dimensiones": "~3 × 3 m (aprox.)",
        "orientacion": "Indeterminada",
        "cerramiento": "Abierto, sin muros próximos",
        "acceso": "No aplica",
        "material": "Piedra local (probable)",
        "tecnica": "No identificable a escala 1:500",
        "relacion_piso": "Meseta norte",
        "muro_principal": "no estimable con seguridad",
        "conjunto": "C (zona abierta norte-central)",
        "estructura_e": "E-10",
        "confianza": "baja",
        "obs_conjunto": "Espacio aislado en zona abierta norte, sin muros adyacentes.",
        "conservacion": "Sin estructura visible en planta",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Exposición alta a viento",
        "material_superficial": "Piedra local dispersa posible",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión eólica",
        "hipotesis": "Elemento aislado: hito, piedra apilada o resto de estructura perecedera.",
        "certeza": "Baja",
    },
    "SI-R24": {
        "romano": "XXIV",
        "forma": "Irregular angosta",
        "config": "Espacio junto a muro diagonal",
        "dimensiones": "~4 × 15 m (aprox.)",
        "orientacion": "Muro diagonal NE–SO",
        "cerramiento": "Semiabierto, 1 muro lineal diagonal",
        "acceso": "Lados largos abiertos",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Al ras del terreno",
        "muro_principal": "20–25 m",
        "conjunto": "A / F (transición conjunto de recintos–sur)",
        "estructura_e": "E-06 / E-14",
        "confianza": "media",
        "obs_conjunto": "Espacio adosado a muro diagonal, articula conjunto de recintos con zona sur.",
        "conservacion": "Muro diagonal continuo y legible",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Erosión por pendiente",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión natural",
        "hipotesis": "Franja adosada a muro diagonal. Posible paso controlado o andén lateral entre el conjunto de recintos y la zona sur.",
        "certeza": "Media",
    },
    "SI-R25": {
        "romano": "XXV",
        "forma": "Oval / subcircular grande",
        "config": "Corral cerrado mayor",
        "dimensiones": "~25 × 20 m (aprox.)",
        "orientacion": "Eje mayor E–O",
        "cerramiento": "Cerrado, 4–5 lados curvos",
        "acceso": "Posible apertura al sur",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Al ras del terreno, leve pendiente",
        "muro_principal": "35–45 m",
        "conjunto": "D (corral oval mayor del oeste)",
        "estructura_e": "E-11",
        "confianza": "alta",
        "obs_conjunto": "Gran corral oval del flanco oeste, contorno continuo.",
        "conservacion": "Muro perimetral continuo y legible",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Erosión por escorrentía",
        "material_superficial": "Piedra local dispersa interior",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión diferencial",
        "hipotesis": "Gran corral oval del flanco oeste. Función pastoril (contención de camélidos) altamente probable.",
        "certeza": "Alta",
    },
    "SI-R26": {
        "romano": "XXVI",
        "forma": "Irregular amplia",
        "config": "Espacio entre muros dispersos",
        "dimensiones": "~12 × 10 m (aprox.)",
        "orientacion": "Indeterminada",
        "cerramiento": "Abierto, 3–4 tramos curvos sueltos",
        "acceso": "Múltiples lados abiertos",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Al ras del terreno",
        "muro_principal": "15–20 m",
        "conjunto": "E (recintos y arcos curvos del extremo oeste)",
        "estructura_e": "E-12 / E-13",
        "confianza": "media",
        "obs_conjunto": "Espacio central entre segmentos murales dispersos del oeste.",
        "conservacion": "Muros parciales legibles",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Erosión natural",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión natural",
        "hipotesis": "Espacio entre muros dispersos. Probable área de actividad pastoril.",
        "certeza": "Baja",
    },
    "SI-R27": {
        "romano": "XXVII",
        "forma": "Curvilínea-lineal",
        "config": "Segmento entre arcos",
        "dimensiones": "~8 × 6 m (aprox.)",
        "orientacion": "Entre dos arcos del SO",
        "cerramiento": "Semiabierto, 2 muros curvos próximos",
        "acceso": "Extremos abiertos entre arcos",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Al ras del terreno",
        "muro_principal": "18–22 m",
        "conjunto": "E (recintos y arcos curvos del extremo oeste)",
        "estructura_e": "E-12 / E-13",
        "confianza": "media",
        "obs_conjunto": "Espacio entre dos arcos del sector SO.",
        "conservacion": "Arcos parcialmente legibles",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Erosión natural",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión natural",
        "hipotesis": "Espacio entre arcos curvos. Posible pasaje o corralillo menor.",
        "certeza": "Media-baja",
    },
    "SI-R28": {
        "romano": "XXVIII",
        "forma": "Irregular abierta",
        "config": "Espacio junto a arco curvo NW",
        "dimensiones": "~15 × 10 m (aprox.)",
        "orientacion": "Asociado al arco E-11",
        "cerramiento": "Abierto, 1 muro curvo principal",
        "acceso": "Múltiples lados abiertos",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Al ras del terreno",
        "muro_principal": "25–35 m",
        "conjunto": "E (arcos curvos del oeste)",
        "estructura_e": "E-11",
        "confianza": "media",
        "obs_conjunto": "Espacio abierto junto al arco curvo NW (E-11).",
        "conservacion": "Arco principal legible",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Erosión por escorrentía",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión natural",
        "hipotesis": "Espacio abierto asociado al arco E-11. Probable corral abierto o área de actividad pastoril.",
        "certeza": "Media",
    },
    "SI-R29": {
        "romano": "XXIX",
        "forma": "Curvilínea-angular",
        "config": "Espacio entre arcos SW",
        "dimensiones": "~10 × 8 m (aprox.)",
        "orientacion": "Entre arcos N y S",
        "cerramiento": "Semiabierto, 2 muros curvos (N y S)",
        "acceso": "Extremos laterales",
        "material": "Mampostería de piedra local",
        "tecnica": "Mampostería en seco (probable)",
        "relacion_piso": "Al ras del terreno",
        "muro_principal": "20–30 m",
        "conjunto": "E (arcos curvos del oeste-SO)",
        "estructura_e": "E-13",
        "confianza": "media",
        "obs_conjunto": "Espacio delimitado por arcos curvos del extremo SW.",
        "conservacion": "Arcos parcialmente legibles",
        "alteraciones_antropicas": "Sin evidencia",
        "alteraciones_naturales": "Erosión natural",
        "material_superficial": "Piedra local dispersa",
        "vegetacion": "Pastizal altoandino",
        "riesgo": "Erosión natural",
        "hipotesis": "Espacio entre arcos curvos del SW. Posible corralillo o paso entre unidades pastoriles.",
        "certeza": "Media-baja",
    },
}

# -----------------------------------------------------------------------------
# DATOS SECTOR II (desde SII-M01)
# -----------------------------------------------------------------------------
SECTOR_II = {
    "SII-R01": {"romano": "I", "forma": "Subrectangular", "config": "Recinto cerrado (cámara inferior del compuesto escalonado)", "dimensiones": "~9 × 8 m (aprox.)", "orientacion": "Eje mayor N–S", "cerramiento": "Cerrado, 4 lados", "acceso": "No identificable a escala 1:500", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Nivel inferior del compuesto escalonado", "muro_principal": "10–12 m", "conjunto": "A (compuesto rectangular escalonado SE)", "estructura_e": "—", "confianza": "alta", "obs_conjunto": "Cámara inferior del compuesto escalonado; contorno claro.", "conservacion": "Contorno continuo en planta; conservación aparente buena", "alteraciones_antropicas": "Sin evidencia en plano", "alteraciones_naturales": "Erosión pluvial moderada probable", "material_superficial": "Piedra local dispersa probable", "vegetacion": "Pastizal de puna (ichu) probable", "riesgo": "Erosión natural", "hipotesis": "Cámara inferior del compuesto rectangular escalonado del suroriente. Probable recinto residencial o de almacenamiento.", "certeza": "Media"},
    "SII-R02": {"romano": "II", "forma": "Irregular pequeña", "config": "Pasaje lateral / anexo", "dimensiones": "~3 × 2 m (aprox.)", "orientacion": "Adosado al costado oriental del conjunto A", "cerramiento": "Semiabierto, 2–3 lados", "acceso": "Conexión lateral con conjunto A", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "3–4 m", "conjunto": "A (compuesto rectangular escalonado SE)", "estructura_e": "—", "confianza": "baja", "obs_conjunto": "Espacio muy pequeño adosado al costado oriental del conjunto.", "conservacion": "Muros parciales legibles", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión natural moderada", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Pequeño anexo/pasaje lateral del compuesto escalonado. Posible espacio de servicio.", "certeza": "Baja"},
    "SII-R03": {"romano": "III", "forma": "Rectangular-subrectangular", "config": "Recinto cerrado (intermedio del compuesto)", "dimensiones": "~8 × 6 m (aprox.)", "orientacion": "Eje mayor N–S", "cerramiento": "Cerrado, 4 lados", "acceso": "No identificable a escala 1:500", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Nivel intermedio del compuesto", "muro_principal": "9–11 m", "conjunto": "A (compuesto rectangular escalonado SE)", "estructura_e": "—", "confianza": "alta", "obs_conjunto": "Recinto intermedio del compuesto escalonado.", "conservacion": "Muros continuos en planta; conservación aparente buena", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión pluvial moderada", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Recinto intermedio del compuesto. Probable función residencial o administrativa.", "certeza": "Media"},
    "SII-R04": {"romano": "IV", "forma": "Subrectangular irregular", "config": "Recinto cerrado principal del tramo medio-sur", "dimensiones": "~12 × 10 m (aprox.)", "orientacion": "Eje mayor N–S", "cerramiento": "Cerrado, 4 lados", "acceso": "No identificable a escala 1:500", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "13–15 m", "conjunto": "A (compuesto rectangular escalonado SE)", "estructura_e": "—", "confianza": "alta", "obs_conjunto": "Recinto principal del tramo medio-sur; planta bien legible.", "conservacion": "Contorno continuo y bien conservado", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión pluvial moderada", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Recinto principal del tramo medio-sur del compuesto escalonado. Posiblemente cámara de mayor jerarquía funcional.", "certeza": "Media-alta"},
    "SII-R05": {"romano": "V", "forma": "Subrectangular", "config": "Anexo cerrado al NE del recinto IV", "dimensiones": "~5 × 4 m (aprox.)", "orientacion": "Adosado al NE del IV", "cerramiento": "Cerrado, 4 lados", "acceso": "Posible conexión con IV", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "5–6 m", "conjunto": "A (compuesto rectangular escalonado SE)", "estructura_e": "—", "confianza": "media", "obs_conjunto": "Pequeño anexo al NE del recinto IV.", "conservacion": "Muros continuos", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión moderada", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Anexo menor del recinto IV. Probable espacio de servicio (depósito, cocina o corral menor).", "certeza": "Media"},
    "SII-R06": {"romano": "VI", "forma": "Curvilínea-lineal", "config": "Espacio abierto delimitado (gran tramo curvo exterior)", "dimensiones": "Franja ~6–10 × 30 m (aprox.)", "orientacion": "Curva NE–SO", "cerramiento": "Abierto, 1 muro curvo principal", "acceso": "Lados largos abiertos", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Sobre ladera oriental", "muro_principal": "28–35 m", "conjunto": "B (muro curvo exterior del borde oriental)", "estructura_e": "—", "confianza": "media", "obs_conjunto": "Corresponde al gran tramo curvo exterior del borde oriental.", "conservacion": "Muro curvo continuo y legible", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión por escorrentía", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión diferencial", "hipotesis": "Gran tramo curvo exterior del borde oriental. Posible muro perimetral o andén de contención.", "certeza": "Media"},
    "SII-R07": {"romano": "VII", "forma": "Lineal-angosta", "config": "Pasaje / franja delimitada superior del compuesto A", "dimensiones": "~4 × 15 m (aprox.)", "orientacion": "Eje mayor E–O", "cerramiento": "Semiabierto, 2 tramos lineales principales", "acceso": "Extremos abiertos", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "15–18 m", "conjunto": "A (compuesto rectangular escalonado SE)", "estructura_e": "—", "confianza": "media", "obs_conjunto": "Franja superior del compuesto rectangular, entre muro alto y recintos inferiores.", "conservacion": "Muros parciales legibles", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión natural", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Franja superior entre muro alto y recintos. Posible pasillo de circulación controlada dentro del compuesto A.", "certeza": "Media"},
    "SII-R08": {"romano": "VIII", "forma": "Subcircular-irregular", "config": "Recinto cerrado curvilíneo", "dimensiones": "Diámetro ~6–7 m (aprox.)", "orientacion": "Planta redondeada", "cerramiento": "Cerrado, 4 lados curvos", "acceso": "No identificable a escala 1:500", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "7–9 m", "conjunto": "C (núcleo curvilíneo central)", "estructura_e": "—", "confianza": "alta", "obs_conjunto": "Recinto curvilíneo del extremo SE del núcleo central.", "conservacion": "Muros curvos continuos y legibles", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión moderada", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Recinto circular del núcleo central. Posible cámara residencial o de almacenamiento de morfología curvilínea.", "certeza": "Media-alta"},
    "SII-R09": {"romano": "IX", "forma": "Angular-irregular", "config": "Pasaje o recinto pequeño de articulación", "dimensiones": "~4 × 3 m (aprox.)", "orientacion": "Angular", "cerramiento": "Semiabierto, 3 lados", "acceso": "Conexión interna", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "5–6 m", "conjunto": "C (núcleo curvilíneo central)", "estructura_e": "—", "confianza": "media", "obs_conjunto": "Espacio de articulación entre VIII, XIII y el borde sur del núcleo.", "conservacion": "Muros parciales legibles", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión natural", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Espacio de articulación interna del núcleo. Posible vano o pequeño nicho entre cámaras.", "certeza": "Media-baja"},
    "SII-R10": {"romano": "X", "forma": "Irregular pequeña", "config": "Anexo lateral al este del conjunto XII", "dimensiones": "~3 × 2 m (aprox.)", "orientacion": "Adosado al este", "cerramiento": "Semiabierto, 2–3 lados", "acceso": "Lateral este", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "4–5 m", "conjunto": "C (núcleo curvilíneo central)", "estructura_e": "—", "confianza": "baja", "obs_conjunto": "Apéndice pequeño al este del conjunto XII.", "conservacion": "Muros parciales", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión natural", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Apéndice pequeño adosado al espacio XII. Posible anexo de servicio.", "certeza": "Baja"},
    "SII-R11": {"romano": "XI", "forma": "Irregular angosta", "config": "Anexo lateral abierto al este", "dimensiones": "~4 × 2.5 m (aprox.)", "orientacion": "Adosado al este", "cerramiento": "Semiabierto, 2–3 lados", "acceso": "Apertura este", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "5–6 m", "conjunto": "C (núcleo curvilíneo central)", "estructura_e": "—", "confianza": "baja", "obs_conjunto": "Espacio estrecho, abierto hacia el este.", "conservacion": "Muros parciales", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión natural", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Espacio estrecho abierto al este. Posible anexo o pasaje lateral.", "certeza": "Baja"},
    "SII-R12": {"romano": "XII", "forma": "Irregular-subrectangular", "config": "Recinto cerrado (cámara oriental del núcleo)", "dimensiones": "~8 × 6 m (aprox.)", "orientacion": "Eje mayor N–S", "cerramiento": "Cerrado, 4 lados", "acceso": "No identificable a escala 1:500", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "10–12 m", "conjunto": "C (núcleo curvilíneo central)", "estructura_e": "—", "confianza": "alta", "obs_conjunto": "Cámara oriental del núcleo central; contorno continuo.", "conservacion": "Contorno continuo y legible", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión moderada", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Cámara oriental del núcleo. Probable función residencial o administrativa.", "certeza": "Media"},
    "SII-R13": {"romano": "XIII", "forma": "Subrectangular", "config": "Recinto cerrado inferior-central del núcleo", "dimensiones": "~8 × 6 m (aprox.)", "orientacion": "Eje mayor N–S", "cerramiento": "Cerrado, 4 lados", "acceso": "No identificable a escala 1:500", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "10–12 m", "conjunto": "C (núcleo curvilíneo central)", "estructura_e": "—", "confianza": "alta", "obs_conjunto": "Recinto inferior-central del núcleo curvilíneo.", "conservacion": "Muros continuos", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión moderada", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Recinto inferior-central del núcleo. Probable función residencial.", "certeza": "Media"},
    "SII-R14": {"romano": "XIV", "forma": "Subcircular irregular", "config": "Recinto cerrado principal del núcleo central", "dimensiones": "~15 × 12 m (aprox.)", "orientacion": "Planta redondeada", "cerramiento": "Cerrado, 4 lados curvos", "acceso": "No identificable a escala 1:500", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "16–18 m", "conjunto": "C (núcleo curvilíneo central)", "estructura_e": "—", "confianza": "alta", "obs_conjunto": "Espacio central dominante del núcleo; mayor superficie relativa.", "conservacion": "Contorno curvilíneo continuo y bien conservado", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión moderada", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Recinto dominante del núcleo central. Posible cámara principal de jerarquía (residencial principal, reunión o ritual).", "certeza": "Media-alta"},
    "SII-R15": {"romano": "XV", "forma": "Irregular pequeña", "config": "Anexo / nicho entre XIV y XVI", "dimensiones": "~4 × 3 m (aprox.)", "orientacion": "Entre XIV y XVI", "cerramiento": "Semiabierto, 2–3 lados", "acceso": "Conexión interna", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "5–7 m", "conjunto": "C (núcleo curvilíneo central)", "estructura_e": "—", "confianza": "media", "obs_conjunto": "Pequeño espacio de enlace entre XIV y XVI.", "conservacion": "Muros parciales legibles", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión moderada", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Espacio de enlace entre XIV y XVI. Posible nicho o vano interior.", "certeza": "Baja"},
    "SII-R16": {"romano": "XVI", "forma": "Subrectangular", "config": "Recinto cerrado del flanco oriental del núcleo", "dimensiones": "~8 × 7 m (aprox.)", "orientacion": "Eje mayor N–S", "cerramiento": "Cerrado, 4 lados", "acceso": "No identificable a escala 1:500", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "10–12 m", "conjunto": "C (núcleo curvilíneo central)", "estructura_e": "—", "confianza": "alta", "obs_conjunto": "Recinto alto del flanco oriental del núcleo.", "conservacion": "Contorno continuo", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión moderada", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Recinto oriental del núcleo. Posible función residencial o de almacenamiento.", "certeza": "Media"},
    "SII-R17": {"romano": "XVII", "forma": "Irregular angosta", "config": "Pasaje o recinto parcial entre XIV y XIII", "dimensiones": "~4 × 3 m (aprox.)", "orientacion": "Entre XIV y XIII", "cerramiento": "Semiabierto, 2–3 lados", "acceso": "Conexión interna", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "5–6 m", "conjunto": "C (núcleo curvilíneo central)", "estructura_e": "—", "confianza": "media", "obs_conjunto": "Espacio estrecho entre XIV y XIII.", "conservacion": "Muros parciales legibles", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión moderada", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Espacio estrecho entre cámaras. Posible pasaje o vano de conexión.", "certeza": "Media-baja"},
    "SII-R18": {"romano": "XVIII", "forma": "Irregular-curvilínea", "config": "Espacio parcialmente delimitado (cuña lateral)", "dimensiones": "~5 × 4 m (aprox.)", "orientacion": "Cuña lateral", "cerramiento": "Semiabierto, 2 lados dominantes", "acceso": "Lados laterales abiertos", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "7–9 m", "conjunto": "C (núcleo curvilíneo central)", "estructura_e": "—", "confianza": "media", "obs_conjunto": "Cuña lateral al oeste del espacio XIV.", "conservacion": "Muros parciales legibles", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión moderada", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Cuña lateral al O del XIV. Posible pequeño anexo o espacio de articulación.", "certeza": "Baja"},
    "SII-R19": {"romano": "XIX", "forma": "Irregular alargada", "config": "Franja alta del subconjunto superior", "dimensiones": "~18 × 5 m (aprox.)", "orientacion": "Eje mayor E–O", "cerramiento": "Semiabierto, 2 tramos mayores", "acceso": "Extremos abiertos", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "20–25 m", "conjunto": "D (subconjunto superior de recintos curvos)", "estructura_e": "—", "confianza": "media", "obs_conjunto": "Franja alta del subconjunto superior; conexión entre recintos menores.", "conservacion": "Muros parciales", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión natural", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Franja alta de conexión en el subconjunto superior. Posible pasillo entre cámaras menores.", "certeza": "Media"},
    "SII-R20": {"romano": "XX", "forma": "Irregular pequeña", "config": "Anexo curvo al NO del subconjunto", "dimensiones": "~3.5 × 3 m (aprox.)", "orientacion": "NO del subconjunto D", "cerramiento": "Semiabierto, 2–3 lados", "acceso": "Apertura lateral", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "5–6 m", "conjunto": "D (subconjunto superior)", "estructura_e": "—", "confianza": "baja", "obs_conjunto": "Espacio pequeño al NO del subconjunto superior.", "conservacion": "Muros parciales", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión natural", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Pequeño anexo curvo del subconjunto superior. Posible espacio de servicio.", "certeza": "Baja"},
    "SII-R21": {"romano": "XXI", "forma": "Irregular pequeña", "config": "Nicho / apéndice del subconjunto D", "dimensiones": "~3 × 2 m (aprox.)", "orientacion": "Borde superior izquierdo", "cerramiento": "Semiabierto, 1–2 lados", "acceso": "Múltiples lados abiertos", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "4–5 m", "conjunto": "D (subconjunto superior)", "estructura_e": "—", "confianza": "baja", "obs_conjunto": "Espacio muy reducido en el borde superior izquierdo del subconjunto.", "conservacion": "Muros parciales", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión natural", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Nicho pequeño en el borde del subconjunto superior. Posible apéndice o esquinero.", "certeza": "Baja"},
    "SII-R22": {"romano": "XXII", "forma": "Curvilínea pequeña", "config": "Recinto pequeño curvilíneo integrado", "dimensiones": "~4 × 4 m (aprox.)", "orientacion": "Planta redondeada", "cerramiento": "Cerrado, 3–4 lados curvos", "acceso": "No identificable a escala 1:500", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "5–6 m", "conjunto": "D (subconjunto superior)", "estructura_e": "—", "confianza": "media", "obs_conjunto": "Recinto pequeño integrado al subconjunto superior.", "conservacion": "Muros curvos legibles", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión moderada", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Pequeño recinto curvilíneo. Posible cámara menor del subconjunto superior.", "certeza": "Media"},
    "SII-R23": {"romano": "XXIII", "forma": "Subcircular pequeña", "config": "Recinto cerrado curvilíneo (cámara superior)", "dimensiones": "Diámetro ~5–6 m (aprox.)", "orientacion": "Planta redondeada", "cerramiento": "Cerrado, 4 lados curvos", "acceso": "No identificable a escala 1:500", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "6–7 m", "conjunto": "D (subconjunto superior)", "estructura_e": "—", "confianza": "media", "obs_conjunto": "Cámara superior de trazo redondeado.", "conservacion": "Contorno curvo continuo", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión moderada", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Cámara circular pequeña del subconjunto superior. Posible recinto residencial menor o depósito.", "certeza": "Media"},
    "SII-R24": {"romano": "XXIV", "forma": "Subrectangular pequeña", "config": "Recinto cerrado pequeño del borde oriental", "dimensiones": "~4 × 3 m (aprox.)", "orientacion": "Eje mayor N–S", "cerramiento": "Cerrado, 4 lados", "acceso": "No identificable a escala 1:500", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "4–5 m", "conjunto": "D (subconjunto superior)", "estructura_e": "—", "confianza": "media", "obs_conjunto": "Pequeño recinto del borde oriental superior.", "conservacion": "Muros continuos legibles", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión moderada", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Pequeño recinto rectangular. Posible cámara auxiliar del subconjunto superior.", "certeza": "Media"},
    "SII-R25": {"romano": "XXV", "forma": "Irregular mínima", "config": "Anexo / nicho diminuto asociado a XXIV", "dimensiones": "~2 × 2 m (aprox.)", "orientacion": "Adosado a XXIV", "cerramiento": "Semiabierto, 1–2 lados", "acceso": "Conexión con XXIV", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "2–3 m", "conjunto": "D (subconjunto superior)", "estructura_e": "—", "confianza": "baja", "obs_conjunto": "Apéndice diminuto asociado a XXIV.", "conservacion": "Muros parciales", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión natural", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Apéndice diminuto del recinto XXIV. Posible nicho o pequeño depósito.", "certeza": "Baja"},
    "SII-R26": {"romano": "XXVI", "forma": "Irregular mínima", "config": "Anexo lateral adosado a XXVII", "dimensiones": "~2 × 2 m (aprox.)", "orientacion": "Adosado lateralmente", "cerramiento": "Semiabierto, 1–2 lados", "acceso": "Conexión con XXVII", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "2–3 m", "conjunto": "E (recinto aislado central-norte)", "estructura_e": "—", "confianza": "baja", "obs_conjunto": "Pequeño espacio adosado al recinto XXVII.", "conservacion": "Muros parciales", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión natural", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Pequeño anexo del recinto XXVII. Posible nicho o depósito menor.", "certeza": "Baja"},
    "SII-R27": {"romano": "XXVII", "forma": "Subcuadrangular", "config": "Recinto cerrado aislado de planta regular", "dimensiones": "~7 × 7 m (aprox.)", "orientacion": "Cuadrangular", "cerramiento": "Cerrado, 4 lados", "acceso": "No identificable a escala 1:500", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "8–10 m", "conjunto": "E (recinto aislado central-norte)", "estructura_e": "—", "confianza": "alta", "obs_conjunto": "Recinto aislado de planta regular en posición central-norte.", "conservacion": "Contorno cuadrangular continuo y bien conservado", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión moderada", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Recinto aislado de planta cuadrangular. Posible unidad residencial independiente o estructura de control.", "certeza": "Media-alta"},
    "SII-R28": {"romano": "XXVIII", "forma": "Irregular pequeña", "config": "Recinto parcialmente cerrado del subconjunto norte", "dimensiones": "~3 × 3 m (aprox.)", "orientacion": "Norte del sector", "cerramiento": "Semiabierto, 3 lados", "acceso": "Lado abierto", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "4–5 m", "conjunto": "F (subconjunto norte de recintos pequeños)", "estructura_e": "—", "confianza": "baja", "obs_conjunto": "Parte del pequeño subconjunto norte.", "conservacion": "Muros parciales", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión natural", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Pequeño recinto del subconjunto norte. Posible unidad doméstica o de servicio.", "certeza": "Baja"},
    "SII-R29": {"romano": "XXIX", "forma": "Curvilínea pequeña", "config": "Anexo curvo del subconjunto norte", "dimensiones": "~3 × 2.5 m (aprox.)", "orientacion": "Adosado a XXVIII / XXX", "cerramiento": "Semiabierto, 2–3 lados", "acceso": "Conexión con XXVIII/XXX", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "3–4 m", "conjunto": "F (subconjunto norte)", "estructura_e": "—", "confianza": "baja", "obs_conjunto": "Espacio pequeño vinculado a XXVIII y XXX.", "conservacion": "Muros curvos parciales", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión natural", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Anexo curvo del subconjunto norte. Posible nicho o pequeño espacio de servicio.", "certeza": "Baja"},
    "SII-R30": {"romano": "XXX", "forma": "Subrectangular abierta", "config": "Recinto parcialmente cerrado en U/L", "dimensiones": "~5 × 4 m (aprox.)", "orientacion": "Norte del sector", "cerramiento": "Semiabierto, 3 lados", "acceso": "Lado abierto (forma en U o L)", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "6–7 m", "conjunto": "F (subconjunto norte)", "estructura_e": "—", "confianza": "media", "obs_conjunto": "Pequeño recinto en U/L del sector norte.", "conservacion": "Muros parciales legibles", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión natural", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Pequeño recinto en U o L del sector norte. Posible cobertizo o depósito abierto.", "certeza": "Baja"},
    "SII-R31": {"romano": "XXXI", "forma": "Curvilínea-lineal", "config": "Segmento mural / franja abierta (aislado centro-oeste)", "dimensiones": "Franja ~4 × 15 m (aprox.)", "orientacion": "Centro-oeste del sector", "cerramiento": "Abierto, 2 muros curvos paralelos", "acceso": "Extremos abiertos", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "14–18 m", "conjunto": "G (tramo curvo aislado del centro-oeste)", "estructura_e": "—", "confianza": "media", "obs_conjunto": "Tramo aislado del centro-oeste; no forma recinto cerrado.", "conservacion": "Muros curvos parciales", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión natural", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Tramo aislado curvo en el centro-oeste. Posible muro de contención o andén corto.", "certeza": "Media"},
    "SII-R32": {"romano": "XXXII", "forma": "Lineal paralela", "config": "Segmento mural doble (alineamiento meridional)", "dimensiones": "Franja ~4 × 25 m (aprox.)", "orientacion": "Eje N–S", "cerramiento": "Abierto, 2 muros paralelos", "acceso": "Extremos abiertos", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "24–30 m", "conjunto": "H (alineamiento doble meridional)", "estructura_e": "—", "confianza": "alta", "obs_conjunto": "Alineamiento doble meridional, muy claro en planta.", "conservacion": "Muros paralelos continuos y legibles", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión natural", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Alineamiento doble meridional. Posible sistema de andenes o pasaje controlado entre muros.", "certeza": "Media"},
    "SII-R33": {"romano": "XXXIII", "forma": "Subrectangular pequeña", "config": "Recinto cerrado aislado del conjunto NO", "dimensiones": "~4 × 4 m (aprox.)", "orientacion": "Cuadrangular", "cerramiento": "Cerrado, 4 lados", "acceso": "No identificable a escala 1:500", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "5–6 m", "conjunto": "I (recinto aislado noroccidental)", "estructura_e": "—", "confianza": "alta", "obs_conjunto": "Recinto interior del conjunto aislado noroccidental.", "conservacion": "Contorno continuo legible", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión moderada", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Recinto interior cuadrangular aislado. Posible cámara residencial periférica.", "certeza": "Media"},
    "SII-R34": {"romano": "XXXIV", "forma": "Curvilínea-alargada", "config": "Espacio abierto delimitado por gran traza curvilínea", "dimensiones": "Franja ~8 × 40 m (aprox.)", "orientacion": "Borde NO", "cerramiento": "Abierto, 1 muro largo principal", "acceso": "Lados largos abiertos", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "35–45 m", "conjunto": "J (traza curvilínea mayor del borde NO)", "estructura_e": "—", "confianza": "media", "obs_conjunto": "Gran traza curvilínea del borde NO; lectura como delimitación abierta.", "conservacion": "Muro curvo continuo legible", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión por escorrentía", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión diferencial", "hipotesis": "Gran traza curvilínea del borde noroccidental. Posible muro perimetral o delimitación del sector.", "certeza": "Media"},
    "SII-R35": {"romano": "XXXV", "forma": "Irregular pequeña", "config": "Anexo / espacio lateral al recinto XXXIII", "dimensiones": "~3 × 2 m (aprox.)", "orientacion": "Adosado a XXXIII", "cerramiento": "Semiabierto, 1–2 lados", "acceso": "Conexión con XXXIII", "material": "Mampostería de piedra local", "tecnica": "Mampostería en seco (probable)", "relacion_piso": "Al ras del terreno", "muro_principal": "2–4 m", "conjunto": "I (recinto aislado noroccidental)", "estructura_e": "—", "confianza": "baja", "obs_conjunto": "Pequeño espacio asociado al recinto aislado XXXIII.", "conservacion": "Muros parciales", "alteraciones_antropicas": "Sin evidencia", "alteraciones_naturales": "Erosión natural", "material_superficial": "Piedra local dispersa", "vegetacion": "Pastizal de puna", "riesgo": "Erosión natural", "hipotesis": "Pequeño anexo del recinto XXXIII. Posible nicho o pequeño depósito.", "certeza": "Baja"},
}


def build_section_3_location(data, coord_line, sec_anterior, sec_siguiente):
    """Construye sección 3 rellenando ubicación relativa, estructura asociada,
    cota estimada y relación con otras unidades."""
    ubicacion = data.get('ubicacion_relativa', data['obs_conjunto'])
    estructura = f"{data['conjunto']}; estructura base {data['estructura_e']}"
    if data['estructura_e'] == "—":
        estructura = f"{data['conjunto']} (sin estructura E-base individual en Sector II)"
    cota = data.get('cota', '~4,190–4,215 msnm (estimada)')
    if sec_anterior == "No aplica" and sec_siguiente == "No aplica":
        rel_txt = "Espacio aislado en la secuencia de la matriz"
    elif sec_anterior == "No aplica":
        rel_txt = f"Primer espacio de la serie; correlativo con el espacio {sec_siguiente}"
    elif sec_siguiente == "No aplica":
        rel_txt = f"Último espacio de la serie; correlativo con el espacio {sec_anterior}"
    else:
        rel_txt = f"Correlativo entre los espacios {sec_anterior} y {sec_siguiente} en la matriz del sector"
    relacion = data.get('relacion', rel_txt)
    return f"""## 3. LOCALIZACIÓN Y ASOCIACIÓN

| Campo | Dato |
|---|---|
| **Ubicación relativa dentro del sector** | {ubicacion} |
| **Estructura / recinto asociado** | {estructura} |
| **Coordenadas aproximadas** | {coord_line} |
| **Cota aproximada** | {cota} |
| **Relación con otras unidades** | {relacion} |

**Secuencia de registro:**
- Espacio anterior en la serie: {sec_anterior}
- Espacio siguiente en la serie: {sec_siguiente}
- Esta secuencia es **correlativa**, no necesariamente de adyacencia espacial.
"""


def build_section_4(data):
    return f"""## 4. REGISTRO ARQUITECTÓNICO DE CAMPO

| Variable | Registro |
|---|---|
| **Forma en planta** | {data['forma']} |
| **Tipo de configuración** | {data['config']} |
| **Dimensiones aproximadas** | {data['dimensiones']} |
| **Orientación** | {data['orientacion']} |
| **Tipo de cerramiento** | {data['cerramiento']} |
| **Muros visibles** | {data['muro_principal']} (longitud aprox. de muro principal) |
| **Acceso / vano** | {data['acceso']} |
| **Material visible** | {data['material']} |
| **Técnica constructiva** | {data['tecnica']} |
| **Relación con piso / nivel** | {data['relacion_piso']} |
| **Conjunto arquitectónico** | {data['conjunto']} |
| **Estructura E asociada** | {data['estructura_e']} |
| **Confianza de lectura planimétrica** | {data['confianza']} |
"""


def build_section_5(data):
    return f"""## 5. CONSERVACIÓN Y EVIDENCIAS

| Variable | Registro |
|---|---|
| **Estado de conservación** | {data['conservacion']} |
| **Alteraciones antrópicas** | {data['alteraciones_antropicas']} |
| **Alteraciones naturales** | {data['alteraciones_naturales']} |
| **Material superficial asociado** | {data['material_superficial']} |
| **Vegetación / cobertura** | {data['vegetacion']} |
| **Riesgo actual** | {data['riesgo']} |
"""


def build_section_6(data, romano, sector_name, plano_base, plano_dist):
    return f"""## 6. INTERPRETACIÓN PRELIMINAR

La presente ficha documenta el **Espacio {romano}** como unidad numerada en la lámina **{plano_dist}**, correlacionado con la planta base **{plano_base}** a través de la matriz de atribución morfológica del sector.

**Lectura morfológica:** {data['obs_conjunto']}

**Hipótesis inicial de trabajo:** {data['hipotesis']}

**Nivel de certeza:** {data['certeza']}.
"""


def fill_ficha(path: Path, data: dict, sector_name: str, plano_base: str, plano_dist: str) -> bool:
    """Reemplaza las secciones 3, 4, 5 y 6 de una ficha con los datos de la matriz."""
    text = path.read_text(encoding="utf-8")

    # Extraer datos existentes de sección 3 (coords y secuencia)
    coord_match = re.search(r"\| \*\*Coordenadas aproximadas\*\* \| (.+?) \|", text)
    coord_line = coord_match.group(1) if coord_match else "—"
    sec_ant_match = re.search(r"Espacio anterior en la serie: (.+?)\n", text)
    sec_sig_match = re.search(r"Espacio siguiente en la serie: (.+?)\n", text)
    sec_anterior = sec_ant_match.group(1) if sec_ant_match else "—"
    sec_siguiente = sec_sig_match.group(1) if sec_sig_match else "—"

    # Secciones 3, 4, 5, 6
    sec3 = build_section_3_location(data, coord_line, sec_anterior, sec_siguiente)
    sec4 = build_section_4(data)
    sec5 = build_section_5(data)
    sec6 = build_section_6(data, data['romano'], sector_name, plano_base, plano_dist)

    # Patrón para reemplazar sección 3 completa (hasta el separador antes de la captura)
    pattern_3 = re.compile(
        r"## 3\. LOCALIZACIÓN Y ASOCIACIÓN\n\n\| Campo \| Dato \|\n\|---\|---\|\n(?:\| \*\*.+?\*\* \| .+? \|\n)+\n\*\*Secuencia de registro:\*\*\n- Espacio anterior en la serie: .+?\n- Espacio siguiente en la serie: .+?\n- Esta secuencia es \*\*correlativa\*\*, no necesariamente de adyacencia espacial\.\n",
        re.DOTALL,
    )
    pattern_4 = re.compile(
        r"## 4\. REGISTRO ARQUITECTÓNICO DE CAMPO\n\n\| Variable \| Registro \|\n\|---\|---\|\n(?:\| \*\*.+?\*\* \| .+? \|\n)+",
        re.DOTALL,
    )
    pattern_5 = re.compile(
        r"## 5\. CONSERVACIÓN Y EVIDENCIAS\n\n\| Variable \| Registro \|\n\|---\|---\|\n(?:\| \*\*.+?\*\* \| .+? \|\n)+",
        re.DOTALL,
    )
    pattern_6 = re.compile(
        r"## 6\. INTERPRETACIÓN PRELIMINAR\n\n.*?(?=\n---\n\n## 7\.)",
        re.DOTALL,
    )

    new_text = pattern_3.sub(sec3, text)
    new_text = pattern_4.sub(sec4, new_text)
    new_text = pattern_5.sub(sec5, new_text)
    new_text = pattern_6.sub(sec6, new_text)

    # Normalizar la caption de la imagen en Sector I ("circulo" -> "círculo")
    new_text = new_text.replace("El circulo rojo", "El círculo rojo")

    # Reformular línea de observación académica (ambas variantes: PP-07 y PP-09)
    new_text = new_text.replace(
        "- Ficha generada automáticamente a partir de la secuencia romana visible en el plano PP-07.",
        "- Registro elaborado a partir de la lectura planimétrica de la lámina PP-07 y la matriz de atribución morfológica del sector.",
    )
    new_text = new_text.replace(
        "- Ficha generada automáticamente a partir de la secuencia romana visible en el plano PP-09.",
        "- Registro elaborado a partir de la lectura planimétrica de la lámina PP-09 y la matriz de atribución morfológica del sector.",
    )

    # Eliminar completamente la sección 8 (CONTROL DE REGISTRO)
    pattern_8 = re.compile(
        r"\n---\n\n## 8\. CONTROL DE REGISTRO\n\n\| Ítem \| Estado \|\n\|---\|---\|\n(?:\| \*\*.+?\*\* \| \[ \] \|\n)+\n---\n",
        re.DOTALL,
    )
    new_text = pattern_8.sub("\n\n---\n", new_text)
    # Normalizar posible triple salto de línea generado
    new_text = re.sub(r"\n{3,}---\n", "\n\n---\n", new_text)

    if new_text == text:
        return False

    path.write_text(new_text, encoding="utf-8")
    return True


def main():
    count_si = count_sii = 0

    for code, data in SECTOR_I.items():
        # Encontrar archivo
        pattern = f"{code}_ESPACIO_*.md"
        matches = list((BASE / "SECTOR_I").glob(pattern))
        if not matches:
            print(f"[!] No encontrado: {code}")
            continue
        ok = fill_ficha(matches[0], data, "Sector I", "PP-06", "PP-07")
        if ok:
            count_si += 1
            print(f"  OK SI {code} {matches[0].name}")

    for code, data in SECTOR_II.items():
        pattern = f"{code}_ESPACIO_*.md"
        matches = list((BASE / "SECTOR_II").glob(pattern))
        if not matches:
            print(f"[!] No encontrado: {code}")
            continue
        ok = fill_ficha(matches[0], data, "Sector II", "PP-08", "PP-09")
        if ok:
            count_sii += 1
            print(f"  OK SII {code} {matches[0].name}")

    print(f"\nTotales: Sector I {count_si}/29  |  Sector II {count_sii}/35")


if __name__ == "__main__":
    main()
