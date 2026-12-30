# Protocolo de Reciclaje Híbrido y Rollback

## 1. Exclusiones Obligatorias

Ignorar siempre en los escaneos:
- Directorios: `.recycle`, `.trash`, `@eadir`, `*.trickplay`, `.git`.
- Archivos acompañantes al indexar multimedia: `.nfo`, `.srt`, `.jpg`, `.png` (solo se mueven **junto** con su archivo principal si la carpeta queda sin otros medios).

## 2. Normalización de Nombres

Para comparar nombres entre `local`, `temp` y `cloud`:
1. Quitar sufijos temporales de descarga (`.!qB`, `.part`, `.tmp`).
2. Pasar a minúsculas.
3. Reemplazar separadores (`.`, `_`, `-`) por espacios simples y colapsar espacios.

## 3. Reglas de Prevalencia

1. **Cloud vs Local**: si el duplicado idéntico existe en el remoto `rclone` (mismo tamaño + nombre normalizado), prevalece la copia en la nube.
2. **Definitivo vs Staging**: entre dos copias locales idénticas, prevalece la carpeta temática definitiva sobre carpetas de clasificación o descargas temporales.
3. **Carpeta contenedora**: si el duplicado es el único archivo de su subcarpeta, reciclar la subcarpeta completa con sus metadatos acompañantes.

## 4. Rollback Instantáneo

Al mover hacia `.recycle/<YYYY-MM-DD>/` dentro del mismo sistema de archivos, la operación es atómica (`mv`) y reversible en segundos sin copiar datos.
