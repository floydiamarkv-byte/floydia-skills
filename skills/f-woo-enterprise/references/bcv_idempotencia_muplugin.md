# Patrón `mu-plugin`: Tasa BCV e Idempotencia en Checkout

## 1. Estructura Recomendada

```
wp-content/mu-plugins/
  floydia-bcv-rate.php         # Transient TTL 4h + fallback seguro + visualización dual
  floydia-checkout-guard.php   # Idempotencia backend + clase JS .is-submitting
```

## 2. Tasa BCV Determinista (`floydia-bcv-rate.php`)

- **Transient**: clave `floydia_bcv_rate`, TTL `4 * HOUR_IN_SECONDS`.
- **Fallback**: guardar la última tasa válida en `wp_options` (`floydia_bcv_rate_last_good`). Si el endpoint devuelve timeout o HTTP != 200, usar `last_good` y registrar log discreto sin romper el frontend.
- **Formato**: calcular VES a partir del precio USD base (`round($usd * $rate, 2)`) sin mutar el precio base en base de datos.

## 3. Idempotencia en Checkout (`floydia-checkout-guard.php`)

1. Generar `idempotency_key` (`wp_generate_uuid4()`) en un campo oculto del formulario de checkout.
2. En frontend JS: al enviar, añadir clase `is-submitting`, deshabilitar el botón y aplicar debounce de `2.5s`.
3. En backend PHP (`woocommerce_checkout_process`):
   - Verificar un transient `wc_idem_<sha256(key)>` con TTL corto (ej. 10 min).
   - Si ya existe para un pedido creado, rechazar el reenvío duplicado devolviendo aviso amigable.
   - Si es nuevo, registrar la marca tras crear el pedido.

## 4. Validación Obligatoria Pre-Deploy

```bash
php -l floydia-bcv-rate.php
php -l floydia-checkout-guard.php
python3 SCRIPTS/agent_preflight.py <sitio>
```
