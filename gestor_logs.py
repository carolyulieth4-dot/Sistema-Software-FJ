import logging
from pathlib import Path

def obtener_logger():
    """Configura un archivo de registro para eventos y errores."""
    carpeta = Path(__file__).parent / "logs"
    carpeta.mkdir(exist_ok=True)
    ruta = carpeta / "sistema.log"

    logger = logging.getLogger("SoftwareFJ")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        manejador = logging.FileHandler(ruta, encoding="utf-8")
        formato = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        manejador.setFormatter(formato)
        logger.addHandler(manejador)

    return logger

logger = obtener_logger()
