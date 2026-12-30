# Flyers y Banners Deterministas (Fallback `$0.00` HTML/SVG → PNG)

## 1. Cuándo Usar

- Cuando los generadores IA devuelven `429`/`403` o cuota agotada.
- Cuando el flyer exige **tipografía exacta**, precios, fechas, teléfonos o logos vectoriales sin distorsión.

## 2. Flujo Recomendado

1. Diseñar un archivo HTML/CSS autocontenido con viewport exacto (ej. `1080x1350` vertical o `1200x628` horizontal).
2. Integrar logos y productos reales como archivos locales inmutables (SVG inline o PNG/WebP).
3. Renderizar a PNG de alta nitidez con:
   ```bash
   python3 SCRIPTS/html_to_png.py --input flyer.html --output flyer.png
   ```
4. Verificar contraste WCAG AA, ausencia de texto recortado y márgenes de seguridad.
5. Exportar versión ligera WebP para web si aplica y validar peso con `scripts/check_webp_budget.py`.
