# Política Coste Cero en Crons, Hermes Jobs y Timers

## 1. Auditoría Rápida (R0)

```bash
# Auditoría oficial de coste
python3 SCRIPTS/audit_cron_cost.py --check

# Inspección local de crontab y timers de usuario
crontab -l 2>/dev/null || echo "SIN_CRONTAB_USUARIO"
systemctl --user list-timers --all 2>/dev/null || true
```

## 2. Anti-Patrones Prohibidos

- Dejar `model: null` o `model: ""` en un job de Hermes cron (hereda el motor por defecto, pudiendo consumir bolsa de pago).
- Lanzar scripts de red sin timeout (`curl` o `ssh` sin `--max-time` / `ConnectTimeout`).
- Usar tareas LLM para comprobaciones mecánicas (ping, espacio en disco, conteo de archivos, salud HTTP).

## 3. Remediación Recomendada

| Caso | Acción correcta |
|---|---|
| Chequeo mecánico | Convertir a script bash/python determinista (`no_agent: true`) |
| Resumen o clasificación ligera | Fijar modelo `$0.00` explícito (`nim_strict` o `:free`) |
| Tarea crítica de pago | Documentar justificación y pedir permiso humano explícito antes de activar |
