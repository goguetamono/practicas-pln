"""
Módulo de preprocesamiento de texto para el proyecto de PLN.
"""

import re
import html
import unicodedata
import emoji
import pandas as pd
import spacy
from nltk.corpus import stopwords

# Regex
RE_ESPACIOS = re.compile(r"\s+")
RE_URL = re.compile(r"(?:https?://|www\.)\S+", flags=re.IGNORECASE)
RE_MENCION = re.compile(r"(?<![.\w])@([A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)*)")
RE_HASHTAG = re.compile(r"(?<!\w)#([\wÁÉÍÓÚÜÑáéíóúñ]+)", flags=re.UNICODE)
RE_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
RE_FECHA = re.compile(r"\b(?:0?[1-9]|[12]\d|3[01])[/.-](?:0?[1-9]|1[0-2])[/.-](?:19|20)\d{2}\b")
RE_NUMERO = re.compile(r"(?<![A-Za-z])\d+(?:[.,]\d+)?")
RE_SIGNOS_REPETIDOS = re.compile(r"([!?¡¿.])\1{2,}")
RE_REPETICION_LETRAS = re.compile(r"([A-Za-zÁÉÍÓÚÑáéíóúñ])\1{2,}", flags=re.IGNORECASE)


# Funciones auxiliares

def es_ausente(texto):
    """Devuelve True si el texto es None, pd.NA o NaN."""
    return texto is None or pd.isna(texto)


def normalizar_espacios(texto):
    """
    Normaliza aspectos técnicos del texto:
    - Convierte entidades HTML a sus caracteres originales.
    - Sustituye secuencias de espacios, tabuladores y saltos de línea por un único espacio.
    - Elimina espacios al principio y al final.
    - Devuelve pd.NA para valores ausentes.
    """
    if es_ausente(texto):
        return pd.NA
    texto = html.unescape(str(texto))
    texto = RE_ESPACIOS.sub(" ", texto)
    return texto.strip()


def extraer_urls(texto):
    """Extrae todas las URLs de un texto."""
    if es_ausente(texto):
        return []
    urls = RE_URL.findall(str(texto))
    return [url.rstrip(".,;:!?)]}\"'") for url in urls]


def contar_urls(texto):
    """Cuenta el número de URLs en un texto."""
    return len(extraer_urls(texto))


def extraer_menciones(texto):
    """Extrae todas las menciones (@usuario) de un texto, sin el símbolo @."""
    if es_ausente(texto):
        return []
    return RE_MENCION.findall(str(texto))


def contar_menciones(texto):
    """Cuenta el número de menciones en un texto."""
    return len(extraer_menciones(texto))


def extraer_hashtags(texto):
    """Extrae todos los hashtags (#tema) de un texto, sin el símbolo #."""
    if es_ausente(texto):
        return []
    return RE_HASHTAG.findall(str(texto))


def contar_hashtags(texto):
    """Cuenta el número de hashtags en un texto."""
    return len(extraer_hashtags(texto))


def extraer_emojis(texto):
    """Extrae todos los emojis de un texto."""
    if es_ausente(texto):
        return []
    return [item["emoji"] for item in emoji.emoji_list(str(texto))]


def contar_emojis(texto):
    """Cuenta el número de emojis en un texto."""
    return len(extraer_emojis(texto))


def eliminar_elementos(texto):
    """
    Elimina URLs, menciones y correos del texto.
    """
    if es_ausente(texto):
        return pd.NA
    resultado = str(texto)
    resultado = RE_EMAIL.sub("", resultado)
    resultado = RE_URL.sub("", resultado)
    resultado = RE_MENCION.sub("", resultado)
    return resultado


def enmascarar_elementos(texto):
    """
    Sustituye URLs, menciones y correos por marcadores (<EMAIL>, <URL>, <USUARIO>).
    """
    if es_ausente(texto):
        return pd.NA
    resultado = str(texto)
    resultado = RE_EMAIL.sub(" <EMAIL> ", resultado)
    resultado = RE_URL.sub(" <URL> ", resultado)
    resultado = RE_MENCION.sub(" <USUARIO> ", resultado)
    return resultado


def reemplazar_emojis_por_marcador(texto):
    """
    Reemplaza todos los emojis por el marcador <EMOJI>.
    """
    if es_ausente(texto):
        return pd.NA
    return emoji.replace_emoji(str(texto), replace=" <EMOJI> ")


def quitar_acentos(texto):
    """
    Elimina los acentos (tildes) del texto, pero NO la eñe (se convierte en n).
    Función experimental.
    """
    if es_ausente(texto):
        return pd.NA
    normalizado = unicodedata.normalize("NFD", str(texto))
    return "".join(c for c in normalizado if unicodedata.category(c) != "Mn")


def limitar_repeticiones(texto):
    """
    Limita las repeticiones de letras a un máximo de 2.
    Por ejemplo: "graciaaaas" → "graciaas", "siiii" → "sii".
    """
    if es_ausente(texto):
        return pd.NA
    return RE_REPETICION_LETRAS.sub(r"\1\1", str(texto))


#Funciones principales

def preparar_texto_normalizado(texto):
    """
    Prepara una versión del texto para análisis lingüístico.
    
    Transformaciones:
    - Normalización de espacios, entidades HTML y caracteres de control.
    - NO se convierten a minúsculas.
    - NO se eliminan tildes, eñes ni emojis.
    - NO se enmascaran URLs, menciones ni hashtags.
    """
    return normalizar_espacios(texto)


def preparar_texto_clasico(texto):
    """
    Prepara una versión del texto para vectorización clásica (Bag of Words, TF-IDF).
    
    Transformaciones:
    - Normalización de espacios.
    - Enmascaramiento de correos, URLs y menciones.
    - Reemplazo de emojis por <EMOJI>.
    - Conversión a minúsculas (casefold).
    - Limitación de repeticiones de letras.
    - NO se quitan acentos (experimento).
    """
    if es_ausente(texto):
        return pd.NA
    
    texto = normalizar_espacios(texto)
    texto = enmascarar_elementos(texto)
    texto = reemplazar_emojis_por_marcador(texto)
    texto = texto.casefold()
    texto = limitar_repeticiones(texto)
    texto = normalizar_espacios(texto)
    
    return texto

#Funciones implementadas de la practica 3

nlp = spacy.load("es_core_news_sm")

NEGACIONES_ES = {
    "no", "nunca", "jamás", "jamas", "tampoco",
    "nada", "ningún", "ninguna", "ninguno", "ni",
}

_stop_nltk = set(stopwords.words("spanish"))
STOPWORDS_SIN_NEGACIONES = _stop_nltk - NEGACIONES_ES

_URL_RE     = re.compile(r"https?://\S+|www\.\S+")
_MENTION_RE = re.compile(r"@\w+")
_HASHTAG_RE = re.compile(r"#\w+")


def tokenizar_con_spacy(
    texto,
    usar_lemas=True,
    minusculas=True,
    eliminar_puntuacion=True,
    eliminar_espacios=True,
    eliminar_stopwords=False,
    usar_is_stop=True,
    lista_stopwords=None,
    preservar_negaciones=True,
    eliminar_numeros=False,
    conservar_marcadores=True,
    marcar_urls=True,
    marcar_menciones=True,
    marcar_hashtags=True,
):
    """Tokeniza `texto` con spaCy de forma configurable. Ver docstring en notebook."""
    if texto is None:
        return []
    if isinstance(texto, float) and pd.isna(texto):
        return []
    if not isinstance(texto, str):
        return []
    if not texto.strip():
        return []

    t = texto
    if marcar_urls:
        t = _URL_RE.sub(" urlmark ", t)
    if marcar_menciones:
        t = _MENTION_RE.sub(" mentionmark ", t)
    if marcar_hashtags:
        t = _HASHTAG_RE.sub(" hashtagmark ", t)

    salida = []
    for tok in nlp(t):
        if eliminar_espacios and tok.is_space:
            continue
        if eliminar_puntuacion and tok.is_punct:
            continue
        if eliminar_numeros and tok.like_num:
            continue

        if tok.text in {"urlmark", "mentionmark", "hashtagmark"}:
            if not conservar_marcadores:
                continue

        if eliminar_stopwords:
            es_negacion = tok.text.lower() in NEGACIONES_ES
            if preservar_negaciones and es_negacion:
                pass
            elif usar_is_stop and tok.is_stop:
                continue
            elif not usar_is_stop:
                lista = lista_stopwords if lista_stopwords is not None \
                        else STOPWORDS_SIN_NEGACIONES
                if tok.text.lower() in lista:
                    continue

        valor = tok.lemma_ if usar_lemas else tok.text
        if minusculas:
            valor = valor.casefold()
        if valor.strip():
            salida.append(valor)
    return salida