# Topología LXC, MikroTik y Reglas de Aislamiento

## 1. Nodos Principales

| Nodo | Dirección / Acceso | Rol | Restricción Clave |
|---|---|---|---|
| **$PRIMARY_HOST** | `$PRIMARY_HOST_IP` (local) | Estación primaria agéntica | Proxy NIM `:8088` solo en `127.0.0.1` |
| **$SECONDARY_HOST** | `$SECONDARY_SSH_TARGET` (DHCP `$LAN_DHCP_RANGE`) | Nodo secundario Omarchy | **Aislada**: prohibida réplica automática $PRIMARY_HOST → $SECONDARY_HOST |
| **Proxmox VE** | `$PVE_HOST` | Hipervisor LXC | Backups `vzdump` a `/mnt/nas`; cero `pct snapshot` en `local-lvm` |
| **MikroTik** | `$ROUTER_HOST` | RouterOS / Firewall | Respaldo previo `/export` antes de mutar reglas |
| **<CT_VAULT>** | `$CT_VAULT_HOST` | Vault Obsidian / Memoria | Preservar disponibilidad de sincronización |
| **<CT_CRITICAL>** | *(protegido)* | Servicio crítico | No detener ni modificar sin orden humana explícita |
| **<CT_QA>** | `$CT_QA_HOST` | Playwright (`:3000`) & QSV | No ejecutar FFmpeg durante sesiones de QA visual |
| **<CT_SEO>** | *(mesh interno)* | Stack SEO auxiliar | Uso `$0.00` antes de APIs de pago |

## 2. Aislamiento de Proxy NIM (`:8088`)

- Escucha obligatoria: `127.0.0.1:8088`.
- Selección de cuentas: `NIM_SELECTION_POLICY=ewma` (penalizar cuentas con `ewma_error >= 0.70`).
- Timeouts recomendados en `TIMEOUT_PROFILES`:
  - `reasoning`: `read >= 180s` (`connect` 8–10s)
  - `fast`: `read >= 60s`
  - `default`: `read >= 90s`

## 3. Resolución DHCP / ARP en LAN

Antes de reportar un host del mesh como caído:
1. Comprobar `ip neigh | grep -i <mac_o_ip>`.
2. Verificar resolución de nombre en `/etc/hosts` para `$SECONDARY_HOST`.
3. Confirmar `ssh -o ConnectTimeout=5 -o BatchMode=yes <host> "echo OK"`.
