---
name: f-harness
description: "Selecciona modos y supervisa telemetria SRE operativa del arnes contra harness_mode.json. Usar para conmutar modelos o doctor de inferencia. NO usar para descomponer proyectos (f-orquestador-floydia) ni auditorias 360 (f-harness-360)."
version: 4.3.0
---

# Skill: f-harness — Centro Unificado del Harness FloydIA

> **Estado del harness (Protocolo v30)**: la versión, el modo activo y los slugs vigentes se resuelven en runtime desde `SCRIPTS/harness_mode.json` (no fijarlos aquí).
> Antes de citar precios, límites o modelos, leerlos del SSOT `harness_mode.json`.
>
> **Fusión 2026-10-13**: unifica `f-harness` (operativa SRE), `f-harness-select` (selector de modo) y `f-harness-workflow` (metodología de roles). Cuerpos íntegros preservados en `references/` (carga bajo demanda).
>
> **Frontera con f-orquestador-floydia (INMUTABLE)**: este skill NO descompone proyectos ni define arquitectura. `f-orquestador-floydia` es el Arquitecto Director (diseña y delega); `f-harness` modo WORKFLOW gobierna la **ejecución** multi-agente de una tarea compleja ya definida (roles, evidencia, tests). Si la petición es "orquesta este proyecto", derivar a `f-orquestador-floydia`.

## 🎯 Enrutamiento interno (Regla Menu-First Obligatoria)

Al invocar `/f-harness`, `/harness`, `/modo` o cualquiera de sus alias, el agente DEBE:
1. **Preguntar siempre al usuario qué modo o marcha desea utilizar** (presentando el catálogo de los 7 modos de `orchestrator_modes` en `SCRIPTS/harness_mode.json` y/o las 6 marchas operativas de `agent_gear.py`: `nvidia_free`, `nvidia_long`, `free_vision`, `free_openrouter`, `opencode_flash`, `opencode_pro`).
2. Consultar el estado activo en `SCRIPTS/harness_mode.json`.
3. Ofrecer la activación de motores de pago de OpenCode Go dentro de la bolsa única de \$60 ponderados/mes (12/5h · 30/sem; PAYG bloqueado) si el usuario elige Modo 4 o Frontier bajo token humano.

| Modo | Triggers dominantes | Referencia a leer |
|---|---|---|
| **SELECTOR DE MODO (PREDETERMINADO)** | `/f-harness`, `/harness`, `/modo`, `/harness-mode`, `/f-harness-select`, `/elegir-modelo` | `references/select.md` |
| **OPERATIVA/SRE** | `/harness-doctor`, `/model-router`, caídas DSH, telemetría | `references/operativa.md` |
| **WORKFLOW (metodología)** | `/f-harness-workflow`, tarea compleja multi-agente | `references/workflow.md` |
| **ESCANEO DE APIs + RANKING** | `/api-scan`, `/escanear-apis`, `/ranking-modelos` | `references/api-scan.md` |
| **OFERTAS X (OpenCode/OpenRouter)** | `/ofertas-x`, `/x-ofertas` | `python3 SCRIPTS/x_offers_probe.py --json` · `references/api-scan.md` §3.8.1 |


## Aliases preservados (transición)

Los antiguos comandos `/f-harness-select` y `/f-harness-workflow` siguen vivos como triggers de este skill y rutean a los modos 2 y 3 directamente. Las carpetas `f-harness-select/` y `f-harness-workflow/` originales viven en `.agents/archived-skills/fusionados-20261013/` (restaurables).

## ⚡ Resumen operativo (sin cargar referencias)

- **Modo activo del harness**: `cat SCRIPTS/harness_mode.json` · cambiar marcha por agente: `python3 SCRIPTS/agent_gear.py set --agent <opencode|dsh|hermes> --gear <marcha> --apply` · modos de catálogo (1–7, ver `references/select.md`): `bash SCRIPTS/harness_mode.sh <N> < /dev/null`.
- **Doctor de motores/DSH**: `python3 SCRIPTS/harness_doctor.py` (pasivo, $0.00).
- **Parser canónico del `.env`**: `SCRIPTS/env_loader.py` (`env_line`, `load_env`). Prohibido `split("=", 1)`.
- **Cuenta OpenCode Go**: resuelta siempre desde `SCRIPTS/opencode_accounts.py` (`agent_gear.py account-set`), nunca hardcodeada.
- **Evidencia antes de Afirmar**: ninguna conmutación o rescate se cierra sin mostrar el JSON/`exit 0` resultante.
- **Notas operativas completas, hallazgos históricos y Runbook v5.1**: consultar bajo demanda [references/notas-operativas.md](references/notas-operativas.md) (Progressive Disclosure, Nivel 2; contenido preservado íntegramente).
