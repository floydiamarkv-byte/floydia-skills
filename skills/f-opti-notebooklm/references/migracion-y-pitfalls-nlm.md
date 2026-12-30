# Migración de Cuadernos y Pitfalls Medidos (`f-opti-notebooklm`)

## 1. Cadena de Migración Segura

Cuando un cuaderno grande no admite `--file` ni borrados:

```bash
python3 SCRIPTS/nlm_rehab_notebook.py --notebook <NOMBRE_SSOT> --dry-run
python3 SCRIPTS/nlm_rehab_notebook.py --notebook <NOMBRE_SSOT>
python3 SCRIPTS/nlm_rebuild_from_dumps.py --dir <backup> --old <id_viejo> --title "<título>"
python3 SCRIPTS/nlm_fill_gaps.py --old <id_viejo> --new <id_nuevo> --dir <backup>
```

Orden obligatorio: exportar → reconstruir → rellenar huecos → depurar duplicados por título →
actualizar SSOT (`id` nuevo y `DEPRECATED_NOTEBOOK_REDIRECTS`) → borrar cuadernos viejos solo tras
verificar que el nuevo responde con citas.

## 2. Consulta Sin Conocer el ID

`python3 SCRIPTS/nlm_consultar.py "pregunta"` enruta al cuaderno con mejor puntuación (`--top N`
o `--notebook <NOMBRE>` para forzar uno).

## 3. Pitfalls Medidos (No Repetir)

1. **`help.mikrotik.com` es SPA**: NotebookLM crea cáscaras vacías. Usar `manual.mikrotik.com`
   (`<ruta>.md`, `/llms.txt`, `/llms-full.txt`), descargar `.md` y subir con `--file`.
2. **Cuadernos grandes mutan a medias**: por encima de ~50-60 ítems, `source add --file` y
   `source delete` fallan (`INVALID_ARGUMENT`), mientras `--text` y `--url` siguen funcionando.
   Para rellenar huecos usar `--text` (`nlm_fill_gaps.py`); para mutación completa, migrar con
   `nlm_rehab_notebook.py`.
3. **`nlm source delete` es global**: `nlm source delete <id> --confirm` (no acepta `notebook_id`).
4. **Títulos SSOT ≠ títulos en Google**: verificar con `nlm notebook list --json` antes de mapear.
5. **`--url` bulk puede fallar en silencio**: comprobar con `nlm source list <id> --json`.
6. **Recuento ≠ contenido**: un ítem indexado puede devolver 0 caracteres en `nlm source content`.
   Medir longitud de contenido en elementos dudosos antes de cerrar migración.
7. **`--wait` puede duplicar bajo carga**: depurar por título conservando el primer `id`.
