from pathlib import Path

BASE = Path(__file__).parent

ENTRADAS = BASE / "Entradas"
RESULTADOS = BASE / "Resultados"
LOGS = BASE / "Logs"

for carpeta in (ENTRADAS, RESULTADOS, LOGS):
    carpeta.mkdir(exist_ok=True)
TEMP = BASE / "Temp"

TEMP.mkdir(exist_ok=True)