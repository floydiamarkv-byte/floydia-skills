# Runbooks de Diagnóstico R0 y Plantilla de Rollback

## 1. Diagnóstico Rápido R0 (Sin Mutación)

```bash
# Recursos locales $PRIMARY_HOST
df -h / /tmp /home
free -h && uptime

# Proxy NIM local (:8088)
curl -sf --max-time 3 http://127.0.0.1:8088/health || echo "NIM_HEALTH_FAIL"

# Estado de contenedores en Proxmox (solo lectura)
ssh -o ConnectTimeout=5 root@$PVE_HOST "pct list && df -h /mnt/nas"

# Vecinos ARP antes de declarar caída
ip neigh show
```

## 2. Auditoría de Servicios y Paridad

```bash
python3 SCRIPTS/harness_surface_audit.py
python3 SCRIPTS/dr_parity_check.py
python3 SCRIPTS/harness_audit_gate.py --profile ci
```

## 3. Regla de Salida Limpia (Anti-Pipe Bug)

Nunca evaluar `$?` después de una tubería (`|`). Usar:
```bash
<comando> > /tmp/sre_check.log 2>&1
RC=$?
echo "EXIT=$RC"
```

## 4. Plantilla de Cambio y Rollback (`R2`)

Antes de ejecutar cualquier mutación en Proxmox, MikroTik o systemd:
- **Objetivo**: qué se cambia y en qué nodo.
- **Evidencia R0**: salida previa que justifica la intervención.
- **Respaldo previo**: comando de backup (`/export`, `cp -a file file.bak`, `vzdump` a `/mnt/nas`).
- **Comando exacto**: acción mínima e idempotente.
- **Verificación post-cambio**: comando R0 que confirma éxito real (no solo `exit 0`).
- **Rollback**: comando exacto para revertir en <60 segundos si falla la verificación.
