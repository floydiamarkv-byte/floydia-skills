---
name: f-visual-assets
description: "Dirección visual IA, generación de flyers/banners, matrices WebP y pipeline Nano Banana → Veo i2v → Scroll-Scrub Canvas. USAR cuando se creen prompts de imagen, flyers o secuencias animadas web con presupuesto KB. NO USAR para diseñar la estructura HTML/CSS (hallmark) ni compilar Elementor (stitch2elementor)."
version: 1.0.0
---

# Skill: Activos Visuales IA, Flyers & WebP (`f-visual-assets` v1.0.0)

> **Propósito**: Producir matrices de prompts consistentes, flyers/banners y secuencias Scroll-Scrub respetando presupuestos WebP estrictos y fallback `$0.00`.

## 1. Reglas Inmutables

1. **Presupuesto WebP obligatorio**:
   - Hero `16:9`: **`< 130 KB`**.
   - Bento / Feature Cards `4:3` o `1:1`: **`< 100 KB`**.
2. **Continuidad de sesión (`K1..Kn`)**: todos los keyframes de una secuencia comparten temperatura Kelvin, lente (ej. `35mm`) y grade cromático.
3. **Guardrails negativos embebidos**: incluir en cada prompt: `no text, no logos, no watermark, no readable labels, no people close-up`.
4. **Producto real inmutable**: si existe foto real del producto/logo del cliente, generar solo el entorno con espacio negativo limpio; componer el producto real después.
5. **Fallback `$0.00`**: ante cuota agotada (`429`/`403`) en generadores IA, usar composición determinista HTML/SVG → PNG vía `SCRIPTS/html_to_png.py`.
6. **Protección <CT_QA>**: prohibido transcodificar con FFmpeg en <CT_QA> durante sesiones de QA visual. Para transcodificación usar Intel QSV (`/dev/dri/renderD128`).

## 2. Flujo de Trabajo

1. Mapear inventario completo (`ID`, `Sección`, `Archivo Destino`, `Ratio`, `Presupuesto KB`, `Prompt EN`).
2. Para modo `SCROLL_SCRUB`: generar keyframes `K1..Kn` → pausar para validación visual → emitir transiciones Veo i2v (`first frame + last frame`, sin audio) → extraer frames WebP → montar `<canvas>` con póster LCP estático.
3. Auditar los archivos generados antes de desplegar:
   ```bash
   python3 .agents/skills/f-visual-assets/scripts/check_webp_budget.py <carpeta_assets> \
     --hero-kb 130 --card-kb 100
   ```
4. Verificar `naturalWidth > 0` y ausencia de `loading="lazy"` en imágenes Hero *above-the-fold*.

## 3. Contrato de Salida

- Tabla Markdown: `| ID | Sección | Archivo Destino | Ratio | Presupuesto KB | Prompt EN |`.
- Bloque opcional de transiciones Veo i2v (`K_i → K_{i+1}`).
- Resultado real de `check_webp_budget.py` (`PASS` / `FAIL`).

## 4. Referencias (Progressive Disclosure)

- `references/prompts_webp_scroll_scrub.md` — Plantillas de prompts EN, continuidad Kelvin/lente y pipeline Veo i2v.
- `references/flyers_svg_html.md` — Flujo determinista HTML/SVG → PNG/WebP para flyers y banners.
