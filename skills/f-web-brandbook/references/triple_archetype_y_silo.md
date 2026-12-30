# Motor Triple-Archetype y Reglas de Arquitectura SILO

## 1. Selección de Arquetipo (Fase 0)

| Arquetipo | Cuándo elegirlo | Presupuesto JS / LCP | Notas clave |
|---|---|---|---|
| **A — `FLAT_COMMERCIAL_B2B`** | Servicios B2B, cotización/RFQ, tráfico móvil lento | JS `< 5 KB` gzip · LCP `<= 2.5s` | Máxima velocidad y claridad comercial |
| **B — `SCROLL_3D_CANVAS`** | Producto físico/hardware premium, narrativa inmersiva | Scrollytelling 60 FPS | HUD HTML semántico WCAG 2.2 AA |
| **C — `HYBRID_HERO_SPOTLIGHT`** | Caso general *(default)* | JS `< 30 KB` gzip · póster `fetchpriority="high"` | Animación montada post-LCP solo en Hero |

## 2. Regla Tracer Bullet

1. Congelar `tokens.css` (variables de color, escala tipográfica, espaciado y radios).
2. Construir y validar la **Home** completa (desktop + móvil `<= 768px` con drawer hamburguesa).
3. Extraer componentes reutilizables (`header`, `footer`, tarjetas, CTAs) antes de abrir páginas secundarias.

## 3. Diseño SILO de Conversión

- Home → Páginas pilar de servicio/categoría → Detalle de solución o caso → Página de contacto/RFQ.
- Cada URL ataca una intención principal única y mantiene enlace claro hacia el CTA primario (WhatsApp/formulario).
