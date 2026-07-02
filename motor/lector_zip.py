from pathlib import Path
from zipfile import ZipFile


def buscar_zips(carpeta):
    """Busca todos los archivos ZIP de una carpeta."""
    return sorted(Path(carpeta).glob("*.zip"))


def contar_pdfs(ruta_zip):
    """Cuenta cuántos archivos PDF hay dentro de un ZIP."""
    with ZipFile(ruta_zip, "r") as archivo_zip:
        pdfs = [
            nombre
            for nombre in archivo_zip.namelist()
            if nombre.lower().endswith(".pdf")
        ]
    return len(pdfs)