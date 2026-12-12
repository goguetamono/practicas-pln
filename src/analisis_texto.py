
"""Funciones de análisis de texto reutilizables."""
import re
import pandas as pd
import numpy as np

SEED = 42


def kwic(ids, documentos_tokens, termino, ventana=5, max_resultados=30,
         modo="forma", textos_originales=None):
    """Keyword in Context (KWIC).

    Parámetros
    ----------
    ids : list[str]
        Identificadores de publicación.
    documentos_tokens : list[list[str]]
        Listas de tokens (contexto) por publicación.
    termino : str
        Término a buscar.
    ventana : int
        Número de tokens de contexto a cada lado (modo="forma").
    max_resultados : int
        Número máximo de resultados a devolver.
    modo : str
        "forma" (búsqueda exacta en tokens) o "lema" (búsqueda en texto_normalizado).
    textos_originales : list[str], opcional
        Textos normalizados, necesarios si modo="lema".

    Devuelve
    --------
    pd.DataFrame con columnas: id_publicacion, izquierda, termino, derecha, modo_busqueda.
    """
    termino_cf = termino.casefold()
    resultados = []

    if modo == "forma":
        for id_doc, tokens in zip(ids, documentos_tokens):
            for i, token in enumerate(tokens):
                if token.casefold() == termino_cf:
                    resultados.append({
                        "id_publicacion": id_doc,
                        "izquierda": " ".join(tokens[max(0, i - ventana):i]),
                        "termino": token,
                        "derecha": " ".join(tokens[i + 1:i + 1 + ventana]),
                        "modo_busqueda": "forma",
                    })
    elif modo == "lema":
        if textos_originales is None:
            raise ValueError("modo='lema' requiere textos_originales")
        patron = re.compile(re.escape(termino_cf), re.IGNORECASE)
        ventana_chars = ventana * 15
        for id_doc, texto in zip(ids, textos_originales):
            if not isinstance(texto, str):
                continue
            for m in patron.finditer(texto):
                ini = max(0, m.start() - ventana_chars)
                fin = min(len(texto), m.end() + ventana_chars)
                resultados.append({
                    "id_publicacion": id_doc,
                    "izquierda": texto[ini:m.start()].strip(),
                    "termino": m.group(0),
                    "derecha": texto[m.end():fin].strip(),
                    "modo_busqueda": "lema",
                })
    else:
        raise ValueError("modo debe ser 'forma' o 'lema'")

    df = pd.DataFrame(resultados)
    if len(df) > max_resultados:
        df = df.sample(n=max_resultados, random_state=SEED).reset_index(drop=True)
    return df
