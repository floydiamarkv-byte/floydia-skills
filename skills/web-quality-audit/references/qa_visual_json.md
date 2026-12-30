# Protocolo <CT_QA> Playwright y QA Visual (Solo JSON)

> Consolidación de los prompts repetitivos de inspección visual multimodal y checklist `#vetado` de `agents-core.md`.

## 1. Entorno Canónico de Captura

- Endpoint remoto Playwright: **<CT_QA> (`$PLAYWRIGHT_WS_ENDPOINT`)**.
- **Prohibido** transcodificar con FFmpeg en <CT_QA> durante sesiones de QA visual.
- Captura con `autoScroll` para forzar carga de imágenes diferidas antes de evaluar el DOM.

## 2. Checklist `#vetado` Obligatorio en DOM y Captura

| Comprobación | Criterio PASS |
|---|---|
| `chromePresent` | Header, footer, menú WP, logo y botón WhatsApp presentes en DOM final |
| `logoSize` | Altura logo en header `<= 40px` (falla si `> 45px`) |
| `socialAndWhatsapp` | Íconos sociales `28px`, botón WhatsApp `38-44px` |
| `hamburgerMobile` | En móvil (`<= 768px`), drawer hamburguesa off-canvas funcional en JS nativo |
| `heroLazyLoad` | Prohibido `loading="lazy"` en Hero o imágenes *above-the-fold* |
| `imagesLoaded` | Todas las `<img>` visibles con `naturalWidth > 0` tras `autoScroll` |
| `edgeCacheAlt` | Marcador `ALT` único comprobado con `curl` (caché edge Bluehost/Newfold) |

## 3. Esquema JSON de QA Visual Multimodal (`agy`)

Cuando se inspeccione una captura real (`PNG`/`WebP`) en modo solo JSON, devolver exactamente:

```json
{
  "verdict": "PASS | WARN | FAIL",
  "viewport": "desktop_1440x900 | mobile_390x844",
  "header_logo_ok": true,
  "hero_above_fold_ok": true,
  "whatsapp_cta_ok": true,
  "contrast_wcag_ok": true,
  "broken_images_or_svgs": [],
  "layout_issues": [],
  "fixes_prioritized": []
}
```

- Evaluar la captura real (no asumir calidad por HTTP 200).
- Si se usa validación fotométrica (`CIELCh` bimodal Delta E + `IoU spatial matching`), adjuntar su salida junto con el JSON.
