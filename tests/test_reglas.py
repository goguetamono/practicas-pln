"""Pruebas de es_llamada_accion_v2 (regla final)."""
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.reglas import es_llamada_accion_v2


# ---------- Casos límite ----------

def test_texto_vacio_no_es_cta():
    assert es_llamada_accion_v2("") is False
    assert es_llamada_accion_v2("   ") is False
    assert es_llamada_accion_v2(None) is False


def test_solo_url_no_es_cta():
    assert es_llamada_accion_v2("<URL>") is False
    assert es_llamada_accion_v2("<USUARIO> <URL>") is False


def test_solo_emoji_no_es_cta():
    assert es_llamada_accion_v2("💜🎗️") is False


# ---------- Positivos: imperativo / 2ª persona ----------

def test_positivo_imperativo():
    assert es_llamada_accion_v2("Únete a nuestra carrera solidaria") is True
    assert es_llamada_accion_v2("Comparte esta noticia con tus contactos") is True
    assert es_llamada_accion_v2("Dona ahora y ayuda a la investigación") is True


def test_positivo_2a_persona():
    assert es_llamada_accion_v2("Te esperamos en la marcha solidaria") is True
    assert es_llamada_accion_v2("Puedes colaborar con nuestra causa") is True
    assert es_llamada_accion_v2("Tu donación cuenta") is True


def test_positivo_perifrasis_invitacion():
    assert es_llamada_accion_v2("Te invitamos a participar en la jornada") is True
    assert es_llamada_accion_v2("Os invitamos a nuestra carrera") is True
    assert es_llamada_accion_v2("Apúntate a nuestra carrera solidaria") is True


def test_positivo_haz_clic():
    assert es_llamada_accion_v2("Haz clic aquí para colaborar") is True


# ---------- Negativos: noticia, crónica, cierre ----------

def test_negativo_noticia_pasado():
    assert es_llamada_accion_v2("La asociación participó ayer en el evento") is False
    assert es_llamada_accion_v2("Colaboraron con varias entidades") is False
    assert es_llamada_accion_v2("La entidad asistió al congreso") is False


def test_negativo_cierre_agradecimiento():
    assert es_llamada_accion_v2("Gracias a todos por vuestro apoyo") is False
    assert es_llamada_accion_v2("Gracias por colaborar con nosotros") is False


def test_negativo_cronica():
    assert es_llamada_accion_v2("Según la crónica, el evento reunió a cientos") is False
    assert es_llamada_accion_v2("El evento se celebró el pasado domingo") is False


def test_negativo_verbo_sin_2a_persona():
    assert es_llamada_accion_v2("La organización colabora con varias entidades") is False
    assert es_llamada_accion_v2("El proyecto participa en el programa europeo") is False
