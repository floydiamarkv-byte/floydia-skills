---
name: f-woo-enterprise
description: "Arquitectura, desarrollo y auditoría segura de tiendas WooCommerce enterprise con multimoneda BCV, idempotencia en checkout, silos SEO y GA4. USAR cuando se construya o modifique catálogo masivo, tasas dinámicas, checkout o Schema de producto. NO USAR para sitios estáticos sin tienda (f-web-brandbook) ni compilación desde Stitch (stitch2elementor)."
version: 1.0.0
---

# Skill: WooCommerce Enterprise (`f-woo-enterprise` v1.0.0)

> **Propósito**: Estandarizar tiendas WooCommerce robustas con conversión dual USD/VES, checkout idempotente, silos SEO sin canibalización y despliegue PHP seguro.

## 1. Reglas Inmutables

1. **Multimoneda BCV determinista**:
   - Precio base almacenado en USD.
   - Tasa VES cacheada en transient WordPress (`bcv_rate`) con **TTL de 4 horas** y fallback fijo seguro ante timeout o HTTP distinto de 200.
   - Visualización dual USD/VES consistente en catálogo, ficha SKU y checkout.
2. **Idempotencia en checkout y AJAX**:
   - Bloqueo inmediato de botón (`is-submitting`) con debounce de `2.5s`.
   - `idempotency_key` criptográfica por sesión validada en backend para impedir pedidos o cobros duplicados.
3. **Arquitectura SILO de 4 niveles**: `Inicio → Sector/Categoría Padre → Familia → Ficha SKU`, evitando canibalización.
4. **Schema JSON-LD y analítica sin PII**: emitir `BreadcrumbList`, `Product` y `Offer` válidos; `dataLayer` GA4 sanitizado (cero correos/teléfonos en claro).
5. **Despliegue PHP seguro**:
   - Prohibido editar `functions.php` de producción en caliente.
   - Encapsular lógica en `wp-content/mu-plugins/`.
   - Ejecutar `php -l`, backup fechado y `python3 SCRIPTS/agent_preflight.py <sitio>` con **exit 0** antes de escribir en producción.
   - En Elementor DB: usar `wp_slash($json)` en `_elementor_data` y array PHP en `_elementor_page_settings`.

## 2. Flujo de Trabajo

1. **Auditoría R0**: revisar categorías/silos actuales, `mu-plugins` activos y flujo de checkout sin mutar.
2. **Implementación en staging**: crear/editar `mu-plugin` modular (tasa BCV + idempotencia) y plantillas JSON-LD / `dataLayer`.
3. **Validación**: `php -l`, prueba de doble click en checkout, verificación visual (header, footer, logo `<=40px`, WhatsApp, imágenes `naturalWidth > 0`).
4. **Cierre**: comprobar marcador `ALT` anti-caché edge y registrar evidencia con `SCRIPTS/evidence_engine.py`.

## 3. Referencias (Progressive Disclosure)

- `references/bcv_idempotencia_muplugin.md` — Patrón modular `mu-plugin` para tasa BCV y checkout idempotente.
- `references/silos_schema_datalayer.md` — Silos 4 niveles, JSON-LD de producto y eventos `dataLayer` GA4.
