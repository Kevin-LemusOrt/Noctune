
import unicodedata

from .Latino import FONT as LATIN_FONT
from .Cirílico import FONT as CYRILLIC_FONT


def normalize_text(text):
    """Normaliza acentos latinos y conserva caracteres cirílicos."""

    # Protegemos la Ё para que no se convierta en Е.
    text = text.replace("ё", "\ue000").replace("Ё", "\ue000")

    normalized = unicodedata.normalize("NFKD", text)

    normalized = "".join(
        char
        for char in normalized
        if not unicodedata.combining(char)
    )

    return normalized.replace("\ue000", "Ё").upper()


def get_glyph(char):
    """Busca el carácter en los alfabetos disponibles."""

    if char in CYRILLIC_FONT:
        return CYRILLIC_FONT[char]

    return LATIN_FONT.get(char, LATIN_FONT[" "])
