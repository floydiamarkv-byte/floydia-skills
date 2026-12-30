---
name: f-web-brandbook
description: "Estrategia de marca, Brandbook v2, selección de arquetipo web Triple-Archetype (A/B/C), arquitectura SILO y copys AIDA anti-AI-slop. USAR cuando se defina una marca nueva, redefinición visual o arquitectura previa al maquetado. NO USAR para compilar código Elementor (stitch2elementor) ni generar activos WebP/flyers (f-visual-assets)."
version: 1.0.0
---

# Skill: Brandbook & Arquitectura Web (`f-web-brandbook` v1.0.0)

> **Propósito**: Definir la base estratégica, visual y de conversión de un sitio antes de escribir código o compilar páginas, asegurando coherencia de marca y cero aspecto genérico.

## 1. Reglas Inmutables

1. **Turno 0**: si existe `state.json` en el proyecto, leerlo y verificar fase/compuerta actual antes de proponer cambios.
2. **Motor Triple-Archetype** (elegir uno en Fase 0):
   - **A (`FLAT_COMMERCIAL_B2B`)**: conversión RFQ directa, JS `< 5 KB` gzip, LCP `<= 2.5s`.
   - **B (`SCROLL_3D_CANVAS`)**: hardware/producto premium, scrollytelling 60 FPS + HUD HTML semántico WCAG 2.2 AA.
   - **C (`HYBRID_HERO_SPOTLIGHT`, default)**: impacto visual solo en Hero (póster estático `fetchpriority="high"`, JS `< 30 KB` gzip).
3. **Anti-AI-Slop**: prohibido centrar todo genéricamente, gradientes saturados artificiales o tipografías por defecto sin personalidad; todo texto/CTA vive en DOM semántico accesible.
4. **Tracer Bullet**: validar primero la **Home completa** reconciliada contra `tokens.css` antes de construir páginas secundarias.

## 2. Flujo de Trabajo

1. **Estrategia y Arquetipo**: definir propuesta de valor, buyer persona, tono de voz y arquetipo A/B/C.
2. **Identidad y Tokens**: fijar paleta HEX (primario, fondo, superficie, acento, texto), contraste WCAG AA y maridaje tipográfico Google Fonts.
3. **Arquitectura SILO y Copy AIDA**: estructurar mapa de URLs sin canibalización y copys orientados a conversión (Atención, Interés, Deseo, Acción).
4. **Handoff limpio**:
   - Diseño UI/HTML → skill `hallmark`.
   - Activos gráficos/WebP/Scroll-Scrub → skill `f-visual-assets`.
   - Compilación Stitch → WordPress/estático → skill `stitch2elementor`.
   - Auditoría final → skill `web-quality-audit`.

## 3. Contrato de Salida

- Documento **Brandbook v2** en Markdown con tokens cromáticos, tipografías, arquetipo elegido, sitemap SILO, placeholders `{{VARIABLE}}` y checklist de handoff.

## 4. Referencias (Progressive Disclosure)

- `references/triple_archetype_y_silo.md` — Criterios de elección A/B/C y reglas de arquitectura SILO.
- `references/plantilla_brandbook_v2.md` — Plantilla canónica lista para rellenar por cliente/marca.
