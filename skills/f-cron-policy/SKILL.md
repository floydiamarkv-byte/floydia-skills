---
name: f-cron-policy
description: "Gobernanza y auditoría de crons, timers systemd y tareas programadas bajo política estricta $0.00. USAR cuando se cree, audite o modifique un crontab, hermes cron o automatización recurrente. NO USAR para mantenimiento general de paquetes (f-master-update) ni cambio manual de gears interactivos (f-harness)."
version: 1.0.0
---

# Skill: Política `$0.00` para Crons y Automatizaciones (`f-cron-policy` v1.0.0)

> **Propósito**: Garantizar que ninguna tarea programada consuma saldo ni cuota de pago por descuido (`model: null` heredado) y verificar cumplimiento mecánico.

## 1. Jerarquía Obligatoria de Coste (`AGENTS.md §10`)

1. **Nivel A — Sin LLM (preferido)**: script determinista (`no_agent: true` en Hermes cron, o entrada directa en `crontab` / timer systemd).
2. **Nivel B — LLM `$0.00` explícito**: para tareas rutinarias que requieran inferencia, fijar explícitamente un modelo `$0.00` (`nim_strict` o `openrouter` `:free`).
   - **Prohibido** dejar `model: null` heredando OpenCode Go u otro motor de pago.
3. **Nivel C — Modelo de pago (excepción)**: solo para tareas críticas de alta complejidad y **con permiso humano explícito previo**.

## 2. Verificación Obligatoria

Antes y después de crear, editar o habilitar cualquier cron o timer:

```bash
python3 SCRIPTS/audit_cron_cost.py --check
```

- **Exit 0**: cumplimiento confirmado.
- **Exit != 0**: corregir el job infractor en ese mismo turno o desactivarlo hasta contar con aprobación explícita.

## 3. Checklist Rápido

- [ ] ¿Puede resolverse con un script determinista sin LLM?
- [ ] Si usa LLM, ¿declara proveedor/modelo `$0.00` de forma explícita?
- [ ] ¿Tiene timeout finito y salida redirigida a log rotado (sin colgarse indefinidamente)?
- [ ] ¿Pasó `python3 SCRIPTS/audit_cron_cost.py --check`?

## 4. Referencias (Progressive Disclosure)

- `references/politica_coste_cero_cron.md` — Ejemplos de remediación para `crontab`, `hermes cron` y timers systemd.
