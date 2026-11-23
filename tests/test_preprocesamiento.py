"""
Pruebas automáticas para el módulo de preprocesamiento.
"""

import pandas as pd
import pytest
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT / "src"))

from preprocesamiento import (
    normalizar_espacios,
    preparar_texto_normalizado,
    preparar_texto_clasico,
    extraer_urls,
    extraer_menciones,
    extraer_hashtags,
    extraer_emojis,
    enmascarar_elementos,
    eliminar_elementos,
    limitar_repeticiones,
)


# PRUEBAS DE NORMALIZACIÓN BÁSICA


def test_normalizar_espacios_conserva_tildes_y_enye():
    """La normalización de espacios no debe eliminar tildes ni eñes."""
    entrada = "Niñez y diagnóstico"
    salida = normalizar_espacios(entrada)
    assert salida == "Niñez y diagnóstico"


def test_normalizar_espacios_elimina_dobles_espacios():
    """La normalización debe reducir múltiples espacios a uno solo."""
    entrada = "Hola    mundo   esto   tiene   muchos   espacios"
    salida = normalizar_espacios(entrada)
    assert salida == "Hola mundo esto tiene muchos espacios"


def test_normalizar_espacios_convierte_saltos_de_linea():
    """Los saltos de línea deben convertirse en espacios."""
    entrada = "Línea 1\nLínea 2\nLínea 3"
    salida = normalizar_espacios(entrada)
    assert salida == "Línea 1 Línea 2 Línea 3"


def test_normalizar_espacios_acepta_ausente():
    """Un valor ausente debe devolver pd.NA."""
    assert pd.isna(normalizar_espacios(pd.NA))
    assert pd.isna(normalizar_espacios(None))


def test_normalizar_espacios_convierte_entidades_html():
    """Las entidades HTML deben convertirse a sus caracteres originales."""
    entrada = "&amp; &lt; &gt; &#39;"
    salida = normalizar_espacios(entrada)
    assert salida == "& < > '"


# PRUEBAS DE EXTRACCIÓN


def test_extraer_urls():
    """Debe extraer las URLs de un texto."""
    texto = "Visita https://ejemplo.org/info para más info"
    urls = extraer_urls(texto)
    assert len(urls) == 1
    assert urls[0] == "https://ejemplo.org/info"


def test_extraer_urls_sin_url():
    """Si no hay URLs, debe devolver una lista vacía."""
    assert extraer_urls("Hola mundo") == []


def test_extraer_menciones():
    """Debe extraer las menciones de un texto."""
    texto = "Gracias @Entidad por vuestro apoyo"
    menciones = extraer_menciones(texto)
    assert len(menciones) == 1
    assert menciones[0] == "Entidad"


def test_extraer_menciones_con_punto():
    """Debe extraer menciones con puntos intermedios."""
    texto = "Síguenos en @Entidad.Oficial"
    menciones = extraer_menciones(texto)
    assert len(menciones) == 1
    assert menciones[0] == "Entidad.Oficial"


def test_extraer_menciones_no_confunde_con_email():
    """No debe confundir el @ de un correo con una mención."""
    texto = "Contacta en info@ejemplo.org"
    menciones = extraer_menciones(texto)
    assert len(menciones) == 0


def test_extraer_hashtags():
    """Debe extraer los hashtags de un texto."""
    texto = "Hoy celebramos el #DiaMundial"
    hashtags = extraer_hashtags(texto)
    assert len(hashtags) == 1
    assert hashtags[0] == "DiaMundial"


def test_extraer_hashtags_con_barra_baja():
    """Debe extraer hashtags con barra baja."""
    texto = "Únete a #Día_Mundial_Enfermedades_Raras"
    hashtags = extraer_hashtags(texto)
    assert len(hashtags) == 1
    assert hashtags[0] == "Día_Mundial_Enfermedades_Raras"


def test_extraer_emojis():
    """Debe extraer los emojis de un texto."""
    texto = "Genial 😍😍😍👏👏"
    emojis = extraer_emojis(texto)
    assert len(emojis) == 5


# PRUEBAS DE ENMASCARAMIENTO Y ELIMINACIÓN


def test_enmascarar_url():
    """Una URL debe convertirse en <URL> (o <url> si se aplica casefold)."""
    salida = preparar_texto_clasico("Visita https://ejemplo.org")
    assert "<url>" in salida


def test_enmascarar_mencion():
    """Una mención debe convertirse en <USUARIO> (o <usuario>)."""
    salida = preparar_texto_clasico("Gracias @Entidad")
    assert "<usuario>" in salida


def test_enmascarar_email():
    """Un correo debe convertirse en <EMAIL> (o <email>)."""
    salida = preparar_texto_clasico("Contacta en info@ejemplo.org")
    assert "<email>" in salida


def test_email_no_se_convierte_parcialmente_en_mencion():
    """Un correo no debe convertirse parcialmente en mención."""
    salida = preparar_texto_clasico("info@ejemplo.org")
    assert "<usuario>" not in salida
    assert "<email>" in salida


def test_conserva_covid_y_stxbp1():
    """Las siglas COVID-19 y STXBP1 no deben destruirse."""
    salida = preparar_texto_clasico("Estudio sobre STXBP1 y COVID-19")
    assert "stxbp1" in salida
    assert "covid-19" in salida


# PRUEBAS DE REPETICIONES


def test_limitar_repeticiones():
    """Las repeticiones de 3 o más letras deben limitarse a 2."""
    salida = limitar_repeticiones("Muchas graciaaaas")
    assert "graciaas" in salida


def test_limitar_repeticiones_multiples():
    """Debe limitar múltiples repeticiones en el mismo texto."""
    salida = limitar_repeticiones("Siiiiii, contentaaaaa")
    assert "sii" in salida.lower()
    assert "contentaa" in salida.lower()


# PRUEBAS DE CASOS VACÍOS Y AUSENTES


def test_texto_vacio():
    """Una cadena vacía debe conservarse como cadena vacía."""
    assert preparar_texto_normalizado("") == ""
    assert preparar_texto_clasico("") == ""


def test_texto_solo_espacios():
    """Una cadena con solo espacios debe convertirse en cadena vacía."""
    assert preparar_texto_normalizado("   ") == ""
    assert preparar_texto_clasico("   ") == ""


def test_valor_ausente():
    """Un valor ausente debe devolver pd.NA en ambas versiones."""
    assert pd.isna(preparar_texto_normalizado(pd.NA))
    assert pd.isna(preparar_texto_clasico(pd.NA))