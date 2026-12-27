---
name: f-harness-360
description: "Ejecuta la auditoria integral y certificacion holistica de la cadena agentica. Usar en validaciones punta a punta. NO usar para conmutacion puntual de modos (f-harness) ni desarrollo web (f-orquestador-floydia)."
version: 2.1.0
author: HermesHP15
metadata:
  hermes:
    tags: [harness, routing, audit, swarm, orchestration, evidence, v30]
    related_skills: [f-harness, api-engine-availability-audit, f-evidence-engine, f-dialogo-externo, f-enjambre-externo]
---

# f-harness-360 — Auditoría Integral de Punta a Punta (Protocolo v30)

Este skill ejecuta la validación holística de toda la cadena agéntica de FloydIA: catálogos de modelos, modos de orquestación, proyección de MCPs, contratos de bucle, centinelas de producción y sincronización multi-agente.

---

## 1. La Invocación Canónica

El ejecutor real del pipeline es `SCRIPTS/harness_full_audit.py` regido por el SSOT declarativo `SCRIPTS/harness_spec.py`:

```bash
cd /home/tec/Dropbox/ANTIGRAVITY_PROJECTS

# Autotest de contrato y paridad binaria (< 2 s):
python3 SCRIPTS/tests/test_harness_contract.py

# Auditoría rápida estructural y SSOT (~25-45 s) — RECOMENDADA PARA SESIONES OPERATIVAS:
python3 SCRIPTS/harness_full_audit.py --run --fast --no-external

# Ciclo completo de certificación (~10 min, incluye banco ciego de 8 tareas y recall de vault):
python3 SCRIPTS/harness_full_audit.py --run

# Escritura / aplicación de catálogo (EXIGE confirmación humana R3 explícita):
python3 SCRIPTS/harness_full_audit.py --run --apply
```

> [!IMPORTANT]
> - Sin `--run` el script imprime ayuda y no ejecuta nada.
> - `--fast` evalúa todas las compuertas estructurales, SSOT, MCP y centinelas sin gastar tiempo en banco ciego ni recall.
> - Cero scripts en `scratch/`: los ejecutables del arnés residen permanentemente en `SCRIPTS/` y `SCRIPTS/harness/`.
> - Cero mutaciones en modo auditoría: `--run` opera en estricto modo Read-Only; solo `--apply` autoriza escrituras atómicas.

---

## 2. Mapa Exhaustivo de Etapas (16 Fases Canónicas)

| # | Etapa | Script / Componente | Qué verifica | Criterio de Éxito |
|---|---|---|---|---|
| **0** | `preflight` | `curl :8088/health` | Proxy local NIM con cuentas C1/C2/C7/C9 activas | Cuentas disponibles > 0 |
| **1** | `registro` | `SCRIPTS/harness/model_state_registry.py --build` | Catálogo vivo de modelos con TTL | 79 entradas validadas |
| **2** | `contexto` | `SCRIPTS/refresh_ctx_from_catalog.py` | Límites reales de contexto de proveedores | `ctx_status` VERIFIED |
| **3** | `lint` | `SCRIPTS/harness/model_state_registry.py --lint` | Sintaxis, IDs canónicos, no duplicados ni inexistentes | 0 errores de lint |
| **4** | `nombres` | `SCRIPTS/apply_model_names.py` | Convención `[Ventana]-[F/Pago]-[Nombre]` (Protocolo v30) | JSONC válido |
| **5** | `allowlist` | `SCRIPTS/gen_c7_allowlist.py` | Regeneración allowlist de modelos gratuitos | YAML generado con modelos |
| **6** | `mcp_proyeccion`| `SCRIPTS/sync_mcp_projection.py --check` | Paridad `permitidos - disabled` en Antigravity | Proyección idéntica a efectiva |
| **7** | `ssot_cadena` | `SCRIPTS/ssot_check.py` | Cadena de 9 dominios SSOT (modos, routing, visión, MCP, matcher, oráculo, centinelas, SKILL.md) | Exit code 0 (COHERENTE) |
| **8** | `gate_produccion`| `SCRIPTS/verify_gate_install.py --audit` | Puerta visual activa, hardlink sin deriva y ausencia de centinelas | Puerta ACTIVA (exit 0) |
| **9** | `contrato_bucle`| `SCRIPTS/check_dsh_loop_contract.py` | Hook `agent/turn-stopping` intacto en DSH | Contrato no roto |
| **10**| `mejora_prompt_gate`| `SCRIPTS/check_mejora_prompt_gate.py --quiet` | Blindaje Turno 0 de `/mejora` | Menú interactivo forzado |
| **11**| `suite_overlay` | `SCRIPTS/suite_overlay_gen.py` | Overlay consumido por la Suite | SIN_DERIVA |
| **12**| `suite_cotejo` | `SCRIPTS/harness/suite_cotejo.py` | Cotejo de paridad de proveedores | Veredicto conforme |
| **13**| `switch` | `SCRIPTS/harness_switch.py --bench 20` | Conmutación atómica GO ⇄ FREE | P95 < 1 ms |
| **14**| `dashboard` | `SCRIPTS/harness_dashboard.py` | Generación de reporte HTML | `dashboard.html` actualizado |
| **15**| `enjambre` | `hermes mcp list` | Disponibilidad real de servidores MCP SSOT | Caídos = 0 |

---

## 3. Lecciones Aprendidas y Casos de Diagnóstico (Bitácora de Incidencias)

### 3.1. Fallo en `ssot_cadena` o `gate_produccion` por Centinelas (`GATE_TOPE.flag` / `GATE_BROKEN.flag`)
- **Síntoma**: La auditoría se tiñe de **ROJO** en etapa 7 u 8 con mensaje:
  `CENTINELA PRESENTE: GATE_TOPE — se cerró un turno con UI sin recibo...`
- **Causa Raíz**: El plugin de cierre de UI bloqueó un turno previo donde se modificó frontend/HTML/CSS sin evidencia visual válida. El centinela **no se autolimpia** para evitar tapar cierres sin evidencia.
- **Protocolo de Resolución**:
  1. Revisar la evidencia que originó el centinela en `scratch/harness_v51/out/GATE_TOPE.flag`.
  2. Retirar el centinela de forma protocolaria ejecutando:
     ```bash
     python3 SCRIPTS/verify_gate_install.py --clear-sentinels
     ```
  3. Dejar constancia formal en `memory-bank/journal/` indicando la razón del retiro.
  4. Re-ejecutar `harness_full_audit.py`.

### 3.2. Los 7 Modos del Catálogo v31 (`harness_mode.json`)
El catálogo tiene **un dueño único** (`harness_mode.json#orchestrator_modes.catalog`). `harness_mode.py`, `harness_mode.sh` y `harness_governor.py` **solo leen**: si alguno vuelve a declarar su propia tabla, la auditoría lo marca como deriva SSOT. La auditoría verifica que el catálogo contenga exactamente estos 7 modos operativos:
1. `zero_cost_free`: NIM estricto `$0.00` sin consumo de bolsa OpenCode Go.
2. `opencode_resilient` **(DEFAULT catálogo)**: OpenCode Go (DeepSeek V4.1 Flash) con fallback resiliente.
3. `swarm_pure_free`: fan-out paralelo 100% gratuito en subagentes con síntesis económica en Go.
4. `frontier_on_demand`: OpenCode Go con escalamiento a frontier bajo token humano (R3).
5. `floydia_director`: DeepSeek V4.1 Flash (conductor) + MiniMax (UI) + especialistas.
6. `nim_first`: conductor NIM free (`nim_strict`) → fallback OpenCode Go; visión con segunda opinión obligatoria.
7. `opencode_only`: solo bolsa OpenCode Go, sin conmutar a NIM/OpenRouter free.

### 3.3. Blindajes H1..H8 Verificados en la Arquitectura
- **Familia Nemotron (actualización 2026-12-25)**: veto levantado por el operador únicamente para los slugs verificados en vivo con `tool_calling` (`nemotron-3.5-super-vl-120b-a12b`, `nemotron-3.5-lightning-30b-a3b`, `nemotron-3-nano-omni-30b-a3b-reasoning`); se mantiene vetado `nvidia/nemotron-3-ultra-550b-a55b` (`404` upstream).
- **Veto a Kimi K3 EOL**: `moonshotai/kimi-k3` está extinguido (`410 Gone`) y terminantemente vetado.
- **Visión Nativa de DeepSeek Flash**: Calibrada 100% (9/9 canarios). Si una tarea tiene `requires_vision: true`, está bloqueado degradar a texto (`ERR_VISION_FALLBACK_BLOCKED`).
- **Sub-buckets de Presupuesto**: 30% tope ($3.60/5h) para modelos pesados (MiniMax/Pro); 70% ($8.40/5h) reservado para DeepSeek Flash.
- **Circuit Breaker con Git Dirty**: Ante 429 con cambios locales pendientes, conmuta a `FREE_READONLY`.

### 3.4. Sincronización Multi-Agente Posterior
Tras cualquier cambio o validación de arnés, ejecutar siempre:
```bash
bash SCRIPTS/sync_skills_multiagent.sh --fix
```
Garantiza 100% de paridad entre Antigravity IDE, OpenCode Desktop y DeepSeek Harness (DSH).
