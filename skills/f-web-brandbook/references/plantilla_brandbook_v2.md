# Plantilla Brandbook v2 (`{{NOMBRE_MARCA}}`)

## 1. Resumen Ejecutivo
- **Marca**: `{{NOMBRE_MARCA}}` | **Industria**: `{{NICHO_MERCADO}}`
- **Dominio**: `{{URL_DESTINO_BASE}}` | **Arquetipo Web**: `{{A / B / C}}`
- **Propuesta de Valor**: `{{PROPUESTA_VALOR}}`

## 2. Audiencia y Tono de Voz
- **Buyer Persona**: `{{AUDIENCIA_OBJETIVO}}`
- **Objeciones principales**: `[Objeción 1]`, `[Objeción 2]`
- **Voz de marca**: `[Directa / Técnica / Cercana]` + palabras prohibidas.

## 3. Design Tokens (`tokens.css`)
- **Color Primario**: `{{HEX_PRIMARIO}}`
- **Fondo / Superficie**: `{{HEX_FONDO}}` / `{{HEX_SUPERFICIE}}`
- **Acento CTA**: `{{HEX_ACENTO}}`
- **Tipografía Títulos**: `{{FONT_HEADINGS}}`
- **Tipografía Cuerpo**: `{{FONT_BODY}}`
- **Ancho Máximo Contenedor**: `{{ANCHO_MAX_CONTENEDOR}}`

## 4. Sitemap SILO y Copy AIDA
| Nivel | URL | Intención | H1 Propuesto | CTA Primario |
|---|---|---|---|---|
| 1 | `/` | Marca / Conversión | `{{H1_HOME}}` | `{{CTA_HOME}}` |
| 2 | `/servicios/` | Comercial | `{{H1_SERVICIOS}}` | `{{CTA_SERVICIOS}}` |
| 3 | `/contacto/` | Transaccional | `{{H1_CONTACTO}}` | `{{CTA_CONTACTO}}` |

## 5. Checklist de Handoff
- [ ] Contraste de texto principal `>= 4.5:1` (WCAG AA).
- [ ] Sin fuentes genéricas por defecto sin justificación.
- [ ] Listo para pasar a `hallmark`, `f-visual-assets` o `stitch2elementor`.
