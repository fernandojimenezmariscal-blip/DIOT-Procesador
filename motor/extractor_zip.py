from pathlib import Path
from zipfile import ZipFile
import shutil


def extraer_zip(ruta_zip, carpeta_destino):
    """
    Extrae un ZIP a una carpeta temporal.
    """

    carpeta_destino = Path(carpeta_destino)

    if carpeta_destino.exists():
        shutil.rmtree(carpeta_destino)

    carpeta_destino.mkdir(parents=True)

    with ZipFile(ruta_zip, "r") as zip_ref:
        zip_ref.extractall(carpeta_destino)

    return carpeta_destino