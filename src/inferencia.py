
"""Funciones de inferencia para el clasificador de llamada a la acción."""
import joblib
import numpy as np
from pathlib import Path

MODELS_DIR = Path(__file__).resolve().parents[1] / "models"
MODEL_PATH = MODELS_DIR / "clasificador_llamada_accion.joblib"


def cargar_modelo(path=MODEL_PATH):
    """Carga el Pipeline entrenado desde disco."""
    return joblib.load(path)


def predecir(textos, modelo=None):
    """Predice etiquetas y probabilidades para una lista de textos.

    Parámetros
    ----------
    textos : list[str]
        Lista de textos a clasificar.
    modelo : Pipeline, opcional
        Modelo ya cargado. Si es None, se carga desde disco.

    Devuelve
    --------
    dict con:
      - "etiquetas": lista de int (0 = no CTA, 1 = CTA)
      - "probabilidades": lista de float (probabilidad de CTA), si el modelo las ofrece
    """
    if modelo is None:
        modelo = cargar_modelo()

    if not isinstance(textos, list):
        raise ValueError("textos debe ser una lista de cadenas")

    textos_limpios = [str(t) if t is not None else "" for t in textos]
    etiquetas = modelo.predict(textos_limpios).tolist()

    probabilidades = None
    if hasattr(modelo, "predict_proba"):
        probabilidades = modelo.predict_proba(textos_limpios)[:, 1].tolist()

    return {
        "etiquetas": etiquetas,
        "probabilidades": probabilidades,
    }
