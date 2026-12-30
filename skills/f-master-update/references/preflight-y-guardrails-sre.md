# Preflight, Contingencia y Guardrails SRE (`f-master-update`)

## 1. Preflight Obligatorio

1. **Cerrojos APT/DPKG**: comprobar con `ps -eo pid,cmd | grep -E "apt-get|dpkg" | grep -v grep` y `sudo -n fuser /var/lib/dpkg/lock-frontend` (evitar `pgrep -af` que se autocorrelaciona).
2. **Espacio en Disco**: validar al menos 500 MB libres en `/` y `/tmp` (`df -m /tmp`).
3. **Aislamiento AppImage**: purgar `LD_LIBRARY_PATH` y `GIO_EXTRA_MODULES` antes de `flatpak` o utilidades del sistema.
4. **Red**: comprobar conectividad básica (`ping -c 1 1.1.1.1` o DNS).
5. **Conflictos Syncthing / Dropbox**: verificar ausencia de `.sync-conflict` o copias de conflicto; si aparecen, validar con `diff` / `git show HEAD:<file>` y mover copias a cuarentena (`~/BACKUPS/dropbox_conflicts_<fecha>/`).
6. **Backup Preventivo en NAS (`--backup`)**: snapshot comprimido replicado al NAS (`$NAS_BACKUP_DIR` o `$NAS_LXC_BACKUP_DIR`) con `.sha256`, metadatos `.json` y `manifest.jsonl`. En Proxmox usar `vzdump` directo al NAS; prohibido acumular snapshots LVM thin en `local-lvm`.
7. **Deriva DHCP**: ante `TIMEOUT` en un nodo del mesh, revisar tabla ARP (`ip neigh | grep -i <mac>`) antes de declararlo apagado. $SECONDARY_HOST se resuelve por `/etc/hosts` (`$SECONDARY_SSH_TARGET`).
8. **Entorno Python**: ejecutar scripts del workspace con `PYTHONPATH=` vacío si aparece contaminación de otro venv (p.ej. error `PIL`).

## 2. Contingencia

- **APT/DPKG**: solo ejecutar `sudo dpkg --configure -a` bajo autorización explícita; nunca `kill -9` sobre `dpkg`.
- **Git**: si un repo está `dirty` o diverge, omitir pull automático y reportar; nunca `git reset --hard`.
- **Degradación Elegante**: si una fase no crítica (p.ej. red NotebookLM) falla, registrar advertencia y continuar.

## 3. Guardrails Inmutables SRE (P0–P14)

1. **Idioma Español**: menús, logs y reportes en español (resumir errores externos en español).
2. **P0 (Secretos)**: reemplazar tokens/`.env` por `[REDACTED]`.
3. **P3 (No `sync` global)**: prohibido ejecutar `sync` sobre carpetas Dropbox/Syncthing.
4. **P4 (Anti-Hang)**: `kill_hung_agents.sh` nunca toca Antigravity IDE, LSPs, Syncthing ni Dropbox.
5. **P8 (Evidencia)**: registrar artefacto SHA-256 en `.session/`.
6. **P9 (AppImage)**: purgar `LD_LIBRARY_PATH` antes de utilidades del sistema.
7. **P10 (Flatpak)**: actualizar `--user` y `--system` por separado; purgar huérfanos con `flatpak uninstall --unused -y`.
8. **P10b (DR y CLI)**: `update_floydia.py` incluye `hermes update --yes --no-gateway-restart`, `uv tool upgrade --all`, `pipx upgrade-all`, `graphify update` y `SCRIPTS/export_dr_bundle.sh`.
9. **P11 (Git)**: solo `git pull --ff-only` sobre árbol limpio.
10. **P12 ("Todo es Todo")**: exigir `dist-upgrade` (DKMS/initramfs) + CLI/IDE/Cockpit Tools.
11. **P13 (Snapshots en NAS)**: prohibidos snapshots LVM thin (`pct snapshot`) en `local-lvm`; usar `vzdump` a `/mnt/nas`.
12. **P14 (BIOS/UEFI $PRIMARY_HOST)**: completado y exento permanentemente de auditoría `fwupdmgr` o listas de pendientes.
