from config import ENTRADAS
from motor.lector_zip import buscar_zips, contar_pdfs


def main():
    print("=" * 60)
    print("        PROCESADOR DIOT CFDI")
    print("             Versión 0.1")
    print("=" * 60)
    print()

    zips = buscar_zips(ENTRADAS)

    if not zips:
        print("No se encontraron archivos ZIP en la carpeta Entradas.")
        return

    print(f"ZIP encontrados: {len(zips)}\n")

    for archivo in zips:

    cantidad = contar_pdfs(archivo)

    print(f"✓ {archivo.name}")
    print(f"   PDFs encontrados: {cantidad}")

    carpeta = TEMP / archivo.stem

    extraer_zip(archivo, carpeta)

    pdfs = list(carpeta.rglob("*.pdf"))
    xmls = list(carpeta.rglob("*.xml"))

    print(f"   PDFs extraídos : {len(pdfs)}")
    print(f"   XML encontrados: {len(xmls)}")
    print()("Proceso terminado.")


if __name__ == "__main__":
    main()

from config import TEMP
from motor.extractor_zip import extraer_zip
from pathlib import Path