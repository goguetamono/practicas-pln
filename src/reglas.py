"""Reglas de detección de llamadas a la acción (CTA)."""
import re

VERBOS_CTA_V0 = [
    "únete", "unete", "participa", "colabora", "dona", "firma",
    "inscríbete", "inscribete", "apúntate", "apuntate", "comparte",
    "difunde", "etiquétanos", "etiquetanos", "síguenos", "siguenos",
    "apoya", "ayuda", "hazte", "consigue", "descarga", "descárgate",
    "descargate", "consulta", "consúltalo", "accede", "pincha",
    "escúchalo", "escuchalo", "vota", "contacta",
]

PATRONES_CTA_V0 = [
    r"\b(puedes|puede|pod[eé]is)\s+(colaborar|donar|participar|apuntarte|inscribirte|ayudar|compartir)\b",
    r"\b(haz|haced)\s+clic\b",
    r"\b(te|os)\s+esperamos\b",
    r"\btu\s+donaci[oó]n\b",
    r"\btu\s+ayuda\b",
    r"\bcolabora\s+con\b",
    r"\bhazte\s+(socio|socia|donante)\b",
]

_RE_CTA = re.compile("|".join(PATRONES_CTA_V0), re.IGNORECASE)


def es_llamada_accion_v0(texto: str) -> bool:
    if not isinstance(texto, str):
        return False
    t = texto.lower()
    if any(v in t for v in VERBOS_CTA_V0):
        return True
    return bool(_RE_CTA.search(t))


VERBOS_CTA_V1 = [
    "únete", "unete", "participa", "colabora", "dona", "firma",
    "inscríbete", "inscribete", "apúntate", "apuntate", "comparte",
    "difunde", "etiquétanos", "etiquetanos", "síguenos", "siguenos",
    "apoya", "ayuda", "hazte", "consigue", "descarga", "descárgate",
    "descargate", "consulta", "consúltalo", "accede", "pincha",
    "escúchalo", "escuchalo", "vota", "contacta", "apunta", "reserva",
    "compra", "adquiere", "regístrate", "registrate", "suscríbete",
    "suscribete", "visita", "entra", "haz", "haced", "ven", "asiste",
    "móntate", "montate", "sube", "compartid", "difundid", "firmad",
]

PATRONES_CTA_V1 = [
    r"\b(puedes|puede|pod[eé]is)\s+(colaborar|donar|participar|apuntarte|inscribirte|ayudar|compartir|firmar|acceder|consultar|descargar|ver|escuchar|leer)\b",
    r"\b(haz|haced)\s+clic\b",
    r"\b(te|os)\s+esperamos\b",
    r"\btu\s+(donaci[oó]n|ayuda|colaboraci[oó]n|aporte|apoyo)\b",
    r"\bcolabora\s+con\b",
    r"\bhazte\s+(socio|socia|donante|voluntari[oa])\b",
    r"\bconoce\s+m[aá]s\b",
    r"\bno\s+olvides\s+\w+",
    r"\bpuedes\s+ver\b",
    r"\besc[uú]chalo\b",
    r"\bpincha\s+aqu[ií]\b",
    r"\baccede\s+a\b",
    r"\bdesc[aá]rgate\b",
    r"\bconsulta\s+(aqu[ií]|m[aá]s)\b",
    r"\bhaz\s+tu\s+(donaci[oó]n|aporte)\b",
]

_EXCLUIR_V1 = re.compile(
    r"\b(particip[oó]|participaron|colabor[oó]|colaboraron|"
    r"asisti[oó]|asistieron|apoy[oó]|apoyaron|"
    r"se\s+present[oó]|se\s+celebr[oó]|se\s+realiz[oó])\b",
    re.IGNORECASE,
)

_RE_CTA_V1 = re.compile("|".join(PATRONES_CTA_V1), re.IGNORECASE)


def es_llamada_accion_v1(texto: str) -> bool:
    if not isinstance(texto, str) or not texto.strip():
        return False
    t = texto.lower()
    if _EXCLUIR_V1.search(t):
        return False
    if any(v in t for v in VERBOS_CTA_V1):
        return True
    return bool(_RE_CTA_V1.search(t))


# --- v2 (regla final) ---
_EXCLUIR_V2 = re.compile(
    r"\b(?:gracias\s+(?:a|por)|en\s+nombre\s+de|feliz\s+(?:d[ií]a|fin\s+de))\b"
    r"|\bseg[uú]n\b|\bel\s+evento\b|\bla\s+jornada\b"
    r"|\bse\s+(?:celebr|present|realiz)[oó]\b"
    r"|\b(?:particip|colabor|asist|apoy)(?:ó|aron)\b"
    r"|\b(?:la|el|las|los|una|un|esta|este|estas|estos)\s+\w+\s+"
    r"(?:colabora|participa|apoya|ayuda|asiste|dona|firma)\b",
    re.IGNORECASE,
)

_VERBOS_CTA_V2 = set(VERBOS_CTA_V1)

_CONTEXTO_2A = re.compile(
    r"\b(?:te|os|tu|tus|vuestro|vuestra|vuestros|vuestras)\b"
    r"|\b(?:puedes|pod[eé]is|puede)\b"
    r"|\b(?:invitamos|esperamos)\b"
    r"|\b(?:haz|haced|ven|venid|sigue|seguid|comparte|compartid|dona|donad|firma|firmad|"
    r"únete|unete|ap[uú]ntate|apuntate|inscr[ií]bete|inscribete|participa|participad|colabora|colaborad)\b",
    re.IGNORECASE,
)

_PATRONES_V2 = re.compile(
    r"\b(?:os|te)\s+invitamos\b"
    r"|\binvitamos\s+a\b"
    r"|\bno\s+(?:te|os)\s+lo\s+pierdas\b"
    r"|\bap[uú]ntate\b|\breserva\s+tu\b|\bconsigue\s+tu\b|\bhazte\s+con\b"
    r"|\bpuedes\s+(?:hacerte|unirte|colaborar|donar|participar|firmar|apuntarte|inscribirte)\b"
    r"|\b(?:te|os)\s+esperamos\b"
    r"|\bhaz\s+clic\b|\bhaced\s+clic\b",
    re.IGNORECASE,
)


def es_llamada_accion_v2(texto: str) -> bool:
    if not isinstance(texto, str) or not texto.strip():
        return False
    t = texto.lower()
    if _PATRONES_V2.search(t):
        return True
    if _EXCLUIR_V2.search(t):
        return False
    if any(v in t for v in _VERBOS_CTA_V2) and _CONTEXTO_2A.search(t):
        return True
    return False


def explicar_llamada_accion_v2(texto: str) -> dict:
    """Devuelve {"es_cta": bool, "evidencia": str} para es_llamada_accion_v2.
    La evidencia es un texto corto legible: "verbo:<lema>", "patron:<texto>", "".
    """
    if not isinstance(texto, str) or not texto.strip():
        return {"es_cta": False, "evidencia": ""}
    t = texto.lower()
    m = _PATRONES_V2.search(t)
    if m:
        return {"es_cta": True, "evidencia": f"patron:{m.group(0).strip()}"}
    if _EXCLUIR_V2.search(t):
        return {"es_cta": False, "evidencia": ""}
    if any(v in t for v in _VERBOS_CTA_V2) and _CONTEXTO_2A.search(t):
        verbo_hit = next(v for v in _VERBOS_CTA_V2 if v in t)
        return {"es_cta": True, "evidencia": f"verbo:{verbo_hit}"}
    return {"es_cta": False, "evidencia": ""}
