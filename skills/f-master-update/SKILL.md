---
name: f-master-update
description: "Ejecuta el mantenimiento integral y actualizacion soberana del sistema en 2 niveles. USAR al actualizar repos, paquetes o SRE. NO USAR para operativa diaria del arnes (f-harness) ni curacion NotebookLM (f-opti-notebooklm)."
version: 2.1.0
protocol: FloydIA-v30
---

# Super Skill: Master Update & SRE Sovereign Governor (`f-master-update` v2.1.0)

> **COMPUERTA ZERO-TOOL TURN 0 (INQUEBRANTABLE)**:
> Al invocarse (`/f-master-update`, `/f-update`, `/f-opti`, `actualizar repos`, `flatpak update`):
> 1. **PROHIBIDA la ejecución o mutación en Turno 0** sin autorización explícita.
> 2. **Emitir el Menú Bento Nivel 1** y detenerse esperando la elección del operador (salvo atajo numérico explícito).

---

## 1. Máquina de Estados

```mermaid
stateDiagram-v2
    [*] --> T0_Master: Invocación
    T0_Master --> Parse_Args: Parseo de flags
    Parse_Args --> Render_Master_Hub: Sin args → Menú Bento Nivel 1
    Parse_Args --> Preflight_Execution: Con args y confirmación
    Render_Master_Hub --> Wait_Choice: Espera operador
    Wait_Choice --> Preflight_Execution: 1, 2, 6
    Wait_Choice --> Submenu_3_4_5: 3 (Bare-Metal) / 4 (SRE) / 5 (f-opti-notebooklm)
    state Preflight_Execution {
        [*] --> SRE_Preflight: Lock dpkg, red, /tmp, NAS
        SRE_Preflight --> Run_Pipeline: OK
        SRE_Preflight --> Abort_Preflight: Fallo crítico
    }
    Run_Pipeline --> Emit_Evidence: SHA256 + ledger .session/
```

---

## 2. Tiers de Riesgo

- **`[RO]` (Read-Only)**: diagnósticos pasivos y status (sin confirmación extra).
- **`[RW]` (Safe-Mutation)**: limpieza de temporales, compactación de memoria, grafo AST y Git `ff-only` (`--dry-run` por defecto).
- **`[IRR]` (Alto Riesgo)**: `apt dist-upgrade`, purga Flatpak (exige `--yes` y confirmación humana).

---

## 3. Menú Bento Nivel 1 — Master Hub

```markdown
╔══════════════════════════════════════════════════════════════════╗
║   F-MASTER-UPDATE — MASTER SRE & SOVEREIGN UPDATE HUB v2.1.0     ║
║                Ecosistema FloydIA ($PRIMARY_HOST / Mesh LXC)              ║
╚══════════════════════════════════════════════════════════════════╝

Responde con el NÚMERO correspondiente:

1. Suite Completa Soberana [RW/IRR | Fases A-D]
   OS (dist-upgrade), CLI/IDE/Cockpit, Flatpak, Memoria, Grafo AST,
   salud NotebookLM, paridad multi-agente y auditoría Git.
2. Optimización Rápida (Quick Wins) [RW | Fase A]
   Temporales, procesos huérfanos, memoria y paquetes sin reinicio.
3. Submenú: Actualización Bare-Metal & Sistema [Nivel 2 | Fase B]
4. Submenú: Optimización & SRE Governor [Nivel 2 | Fase A]
5. Submenú: Base de Verdad NotebookLM [Delega a f-opti-notebooklm]
6. Auditoría & Sync Git (--ff-only) [RW | Fase D]
0. Salir del Hub
```

---

## 4. Preflight, Guardrails y Contingencia

Antes de mutar el sistema, revisar y aplicar las reglas completas en `references/preflight-y-guardrails-sre.md`:
- Cerrojos APT/DPKG con `ps` + `fuser` (no `pgrep -af`).
- Backup preventivo obligatorio en NAS (`/mnt/nas`), prohibido snapshots LVM thin (`local-lvm`).
- `LD_LIBRARY_PATH` purgado (AppImage) y `PYTHONPATH=` vacío para scripts del workspace.
- Cero secretos en logs (`[REDACTED]`), cero `sync` global en Dropbox/Syncthing, BIOS/UEFI $PRIMARY_HOST exento (P14).
- Salidas en español; ledger idempotente en `.session/master_update_last_run.json` con backups `.bak`.

---

## 5. Cierre Obligatorio — Contrato 21 ("todo es todo")

Antes de declarar «todo», «cerrado» o «terminado»:

```bash
python3 SCRIPTS/estado_global.py     # debe salir 0
```

- **Exit 0**: se puede cerrar citando el veredicto y evidencia SHA-256.
- **Exit 1**: ejecutar las acciones accionables en el mismo turno.
- **Exit 2**: declarar `DEGRADADO` indicando el nodo no comprobable.

---

## 6. Referencias (Progressive Disclosure)

- `references/preflight-y-guardrails-sre.md` — Preflight, contingencia y guardrails P0–P14.
- `references/submenus-nivel2.md` — Submenús especializados de Nivel 2.
- `references/pipeline-fases.md` — Matriz de fases A → D y verificación.
- `references/timeouts-anti-hang.md` — Timeouts canónicos y reglas anti-hang.
- `references/paridad-multi-agente.md` — Trinidad canónica y paridad entre agentes.
