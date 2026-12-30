---
name: f-sre-proxmox-mikrotik
description: "Diagnóstico, operación y remediación segura R0→R2 en Proxmox VE, LXC, MikroTik RouterOS y hosts Linux $PRIMARY_HOST/$SECONDARY_HOST. USAR cuando se audite o modifique infraestructura, SSH, contenedores, firewall, systemd o proxy NIM local. NO USAR para mantenimiento general de paquetes (f-master-update) ni auditoría de modelos/cuotas (f-harness-360)."
version: 1.0.0
---

# Skill: SRE Proxmox, MikroTik & Linux (`f-sre-proxmox-mikrotik` v1.0.0)

> **Propósito**: Operar infraestructura crítica con disciplina `R0→R2`, doble reloj anti-hang y plan de rollback verificable antes de mutar cualquier nodo.

## 1. Compuertas de Riesgo (`R0 → R2`)

- **`R0` (Solo Lectura)**: inspección, salud, estado de servicios, `pct list`, `ip neigh`, logs y `scripts/sre_readonly_probe.sh`. Ejecución directa.
- **`R1` (Local)**: ajustes en scripts o documentación local sin tocar red ni hipervisor.
- **`R2` (Infraestructura / Red / LXC)**: exige consulta previa a `SCRIPTS/graph_index.py search`, plan de rollback escrito y confirmación explícita del operador antes de mutar Proxmox (`$PVE_HOST`), MikroTik (`$ROUTER_HOST`) o hosts remotos.

## 2. Guardrails Inmutables

1. **Doble reloj anti-hang**: control, health, catálogo y SSH con timeout `<= 20s`; inferencia LLM con `90-120s` (no abortar streams de razonamiento vivos).
2. **$SECONDARY_HOST aislada**: prohibido replicar configuraciones automáticamente desde $PRIMARY_HOST hacia $SECONDARY_HOST (`$SECONDARY_SSH_TARGET`, DHCP vía `/etc/hosts`).
3. **Proteger <CT_CRITICAL>**: no detener, purgar ni alterar recursos de <CT_CRITICAL> sin orden humana expresa.
4. **Proxy NIM en loopback**: el proxy `:8088` escucha solo en `127.0.0.1` (prohibido exponer en `0.0.0.0`). Usar política `ewma` (evitar cuentas con `ewma_error >= 0.70`).
5. **Backups en NAS**: usar `vzdump` comprimido (`zstd`) directo al NAS (`/mnt/nas`); prohibido dejar snapshots LVM thin (`pct snapshot`) en `local-lvm`.
6. **Cero secretos en logs**: jamás imprimir llaves o `.env` en salida; reemplazar por `[REDACTED]`.
7. **Diagnóstico antes de declarar caída**: ante `TIMEOUT` en un nodo LAN, revisar tabla ARP (`ip neigh`) antes de asumir host apagado.

## 3. Flujo Operativo

1. Ejecutar sonda solo-lectura local:
   ```bash
   bash .agents/skills/f-sre-proxmox-mikrotik/scripts/sre_readonly_probe.sh
   bash .agents/skills/f-sre-proxmox-mikrotik/scripts/sre_readonly_probe.sh --mesh
   ```
2. Verificar superficies del arnés si el incidente afecta conectividad o proxy:
   ```bash
   python3 SCRIPTS/harness_surface_audit.py
   python3 SCRIPTS/dr_parity_check.py
   ```
3. Si existe un fallo no trivial, registrar causa raíz y regla preventiva:
   ```bash
   python3 SCRIPTS/error_reflexion.py log --sig <FIRMA> --domain infra \
     --symptom "..." --root-cause "..." --rule "..." --agent <agente>
   ```
4. Ante cambios `R2`, emitir plan con comando exacto, impacto y **rollback inmediato** antes de ejecutar.

## 4. Referencias (Progressive Disclosure)

- `references/topologia_lxc_mikrotik.md` — Mapa de nodos, aislamiento <CT_QA> y reglas MikroTik/NAS.
- `references/runbooks_diagnostico.md` — Comandos R0 de diagnóstico y plantilla de rollback.
