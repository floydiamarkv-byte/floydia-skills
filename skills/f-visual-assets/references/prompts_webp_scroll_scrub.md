# Matriz de Prompts WebP y Pipeline Nano Banana → Veo i2v → Scroll-Scrub

## 1. Estructura de Prompt en Inglés

Cada fila debe especificar:
1. **Sujeto y acción** (con espacio negativo limpio para HUD/tipografía).
2. **Entorno y materiales** (sin texto inventado ni etiquetas técnicas falsas).
3. **Iluminación y color** (ej. `5600K daylight, soft key light, deep slate background #0A0E17`).
4. **Óptica** (ej. `35mm lens, f/2.8, subtle depth of field, editorial industrial photography`).
5. **Guardrails negativos obligatorios**:
   `no text, no logos, no watermark, no readable labels, no people close-up`.

## 2. Pipeline Scroll-Scrub (`K1..Kn`)

1. **Keyframes (Nano Banana / Gemini Image)**: generar `K1..Kn` en la **misma sesión** manteniendo idéntica paleta, Kelvin y distancia focal.
2. **Pausa de validación**: revisar coherencia visual antes de animar.
3. **Transiciones Veo i2v**: modo `first frame + last frame` (`K_i → K_{i+1}`), clips sin audio, movimiento de cámara suave y continuo.
4. **Montaje web**:
   - Unir clips con crossfade de `12` frames y extraer secuencia WebP.
   - Póster estático Hero con `fetchpriority="high"` (sin `loading="lazy"`).
   - Montar `<canvas>` scrub tras el primer render LCP para no penalizar CWV.

## 3. Presupuestos de Entrega

| Tipo de Activo | Ratio | Formato | Límite |
|---|---|---|---|
| Hero Banner | `16:9` | WebP | `< 130 KB` |
| Feature / Bento Card | `4:3` o `1:1` | WebP | `< 100 KB` |
| Frames Scroll-Scrub | `16:9` | WebP | optimizado para carga progresiva |
| Producto Real | original | WebP/PNG | píxel inmutable compuesto en capa superior |
