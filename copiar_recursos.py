"""Copia los resultados generados por Quarto al directorio de publicación."""
from pathlib import Path
import shutil

raiz = Path(__file__).resolve().parent
destino = raiz / "docs"
for carpeta in ("figuras", "verificacion"):
    origen = raiz / carpeta
    if origen.is_dir():
        shutil.copytree(origen, destino / carpeta, dirs_exist_ok=True)
(destino / ".nojekyll").touch()
