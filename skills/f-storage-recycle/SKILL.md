---
name: f-storage-recycle
description: "Auditoría solo-lectura de duplicados y reciclaje seguro reversible a .recycle/ en almacenamiento local, NAS/NFS y Google Drive (rclone). USAR cuando se limpie espacio, cotejen duplicados o planifique liberación de disco sin pérdida. NO USAR para mantenimiento de paquetes del sistema (f-master-update) ni backups de contenedores Proxmox (f-sre-proxmox-mikrotik)."
version: 1.0.0
---

# Skill: Almacenamiento & Reciclaje Seguro (`f-storage-recycle` v1.0.0)

> **Propósito**: Detectar duplicados y liberar espacio en almacenamiento híbrido (Local / Temp / Cloud) con **cero borrado destructivo** y rollback instantáneo vía `.recycle/`.

## 1. Guardrails Inmutables

1. **Compuerta `R0 → R2`**: siempre ejecutar primero auditoría solo-lectura (`scripts/dedup_manifest_dryrun.py`). Mover a `.recycle/` exige aprobación explícita del operador.
2. **Prohibido borrado destructivo**: nunca eliminar archivos directamente; mover los redundantes hacia `.recycle/` en la **raíz del mismo sistema de archivos** para permitir rollback instantáneo.
3. **Preflight anti-hang**: validar cada montaje `/mnt/*` con `timeout 1.5s stat -f <ruta>` antes de recorrer subcarpetas.
4. **Regla Cloud (cero descarga)**: en remotos `rclone`, usar solo metadatos (`rclone lsf -R --files-only --format "sp" --separator ";" <remoto>`). Prohibido calcular hashes descargando streams.
5. **Verificación de supervivientes**: antes de mover cualquier copia local a `.recycle/`, confirmar que la copia definitiva (nube o biblioteca principal) existe y está completa.

## 2. Políticas de Cotejo

- **Local vs Local**: tamaño exacto en bytes + nombre normalizado.
- **Cloud vs Local**: tamaño exacto en bytes + nombre normalizado (prevalece Cloud cuando ambos son idénticos).
- **Temp vs Definitivo**: solo nombre normalizado (suprimir sufijos temporales como `.!qB` y colapsar separadores), ignorando tamaño.

## 3. Ejecución R0 (Solo Lectura)

```bash
python3 .agents/skills/f-storage-recycle/scripts/dedup_manifest_dryrun.py \
  --local /ruta/biblioteca --temp-dir /ruta/descargas_temp --output scratch/dedup_manifest.json
```

El script genera un manifiesto JSON con hash SHA-256 sin mover ni borrar archivos.

## 4. Referencias (Progressive Disclosure)

- `references/protocolo_reciclaje_hibrido.md` — Exclusiones, acompañantes, prevalencia de carpetas y rollback.
