# Silos SEO (4 Niveles), JSON-LD y `dataLayer` GA4

## 1. Taxonomía SILO Sin Canibalización

```
Nivel 1: /                      (Inicio / Propuesta de valor global)
Nivel 2: /categoria-padre/      (Sector o familia principal)
Nivel 3: /categoria-padre/sub/  (Línea o aplicación específica)
Nivel 4: /producto/sku-slug/    (Ficha SKU transaccional)
```

- Cada nivel enlaza hacia arriba (breadcrumb) y hacia abajo (subcategorías/SKUs).
- Evitar duplicar intención de búsqueda entre categoría y página editorial.

## 2. Schema JSON-LD Mínimo

- En listados y fichas: `BreadcrumbList` coincidiendo con la jerarquía visible.
- En ficha SKU: `Product` con `name`, `sku`, `image`, `description` y `Offer` (`price`, `priceCurrency`, `availability`, `url`).
- Validar ausencia de warnings críticos en herramientas de resultados enriquecidos.

## 3. Eventos `dataLayer` GA4 (Privacy-First)

Emitir únicamente identificadores no personales:
- `view_item_list` (categorías y búsquedas)
- `view_item` (ficha SKU)
- `add_to_cart`
- `begin_checkout`
- `purchase` (`transaction_id`, `value`, `currency`, `items`)

**Prohibido** enviar correos, teléfonos, direcciones o documentos de identidad en claro dentro de `dataLayer`.
