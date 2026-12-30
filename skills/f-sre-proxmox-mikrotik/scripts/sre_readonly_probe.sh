#!/usr/bin/env bash
# sre_readonly_probe.sh — Sonda SRE estrictamente R0 (solo lectura).
# Define SRE_MESH_TARGETS="user@host1 user@host2" para comprobar nodos remotos.
set -euo pipefail

CHECK_MESH=false
for arg in "$@"; do
    case "$arg" in
        --mesh) CHECK_MESH=true ;;
        -h|--help)
            echo "Uso: sre_readonly_probe.sh [--mesh]"
            echo "Inspección R0 local (disco, RAM, carga, salud NIM :8088) y conectividad SSH opcional."
            echo "Variables opcionales: NIM_HEALTH_URL (default http://127.0.0.1:8088/health), SRE_MESH_TARGETS"
            exit 0
            ;;
    esac
done

NIM_HEALTH_URL="${NIM_HEALTH_URL:-http://127.0.0.1:8088/health}"

echo "=== SRE READONLY PROBE (R0) ==="
echo "Host: $(hostname) | Fecha: $(date -Is)"
echo "--- Carga y Memoria ---"
uptime
free -h | head -n 2
echo "--- Disco ---"
df -h / /tmp 2>/dev/null || df -h /
echo "--- Proxy NIM ($NIM_HEALTH_URL) ---"
if command -v curl >/dev/null 2>&1; then
    if curl -sf --max-time 3 "$NIM_HEALTH_URL" >/tmp/nim_probe.$$ 2>/dev/null; then
        echo "OK: $NIM_HEALTH_URL responde"
        head -c 240 /tmp/nim_probe.$$; echo
    else
        echo "WARN: $NIM_HEALTH_URL sin respuesta (timeout 3s)"
    fi
    rm -f /tmp/nim_probe.$$
else
    echo "INFO: curl no disponible"
fi

if [[ "$CHECK_MESH" == "true" ]]; then
    echo "--- Conectividad Mesh SSH (ConnectTimeout=5, BatchMode=yes) ---"
    if [[ -z "${SRE_MESH_TARGETS:-}" ]]; then
        echo "  INFO: define SRE_MESH_TARGETS='user@host1 user@host2' para probar nodos remotos"
    else
        for target in $SRE_MESH_TARGETS; do
            if ssh -o BatchMode=yes -o ConnectTimeout=5 -o StrictHostKeyChecking=accept-new "$target" "echo OK" >/dev/null 2>&1; then
                echo "  OK: $target"
            else
                echo "  UNREACHABLE: $target (revisar 'ip neigh' antes de asumir caída)"
            fi
        done
    fi
fi
exit 0
