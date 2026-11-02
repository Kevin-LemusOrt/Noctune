import textwrap
import unicodedata

_BLOCK = "█"

_FONT = {
    "A": ("███", "█ █", "███", "█ █", "█ █"),
    "B": ("██ ", "█ █", "██ ", "█ █", "██ "),
    "C": (" ███", "█   ", "█   ", "█   ", " ███"),
    "D": ("██ ", "█ █", "█ █", "█ █", "██ "),
    "E": ("███", "█  ", "██ ", "█  ", "███"),
    "F": ("███", "█  ", "██ ", "█  ", "█  "),
    "G": (" ███", "█   ", "█ ██", "█  █", " ███"),
    "H": ("█ █", "█ █", "███", "█ █", "█ █"),
    "I": ("███", " █ ", " █ ", " █ ", "███"),
    "J": ("███", "  █", "  █", "█ █", "██ "),
    "K": ("█ █", "█ █", "██ ", "█ █", "█ █"),
    "L": ("█  ", "█  ", "█  ", "█  ", "███"),
    "M": ("█   █", "██ ██", "█ █ █", "█   █", "█   █"),
    "N": ("█  █", "██ █", "█ ██", "█  █", "█  █"),
    "O": ("███", "█ █", "█ █", "█ █", "███"),
    "P": ("███", "█ █", "███", "█  ", "█  "),
    "Q": ("███", "█ █", "█ █", "███", "  ██"),
    "R": ("██ ", "█ █", "██ ", "█ █", "█ █"),
    "S": (" ███", "█   ", " ███", "   █", "███ "),
    "T": ("█████", "  █  ", "  █  ", "  █  ", "  █  "),
    "U": ("█ █", "█ █", "█ █", "█ █", "███"),
    "V": ("█   █", "█   █", "█   █", " █ █ ", "  █  "),
    "W": ("█   █", "█   █", "█ █ █", "██ ██", "█   █"),
    "X": ("█ █", "█ █", " █ ", "█ █", "█ █"),
    "Y": ("█ █", "█ █", " █ ", " █ ", " █ "),
    "Z": ("███", "  █", " █ ", "█  ", "███"),
    "0": ("███", "█ █", "█ █", "█ █", "███"),
    "1": (" █ ", "██ ", " █ ", " █ ", "███"),
    "2": ("███", "  █", "███", "█  ", "███"),
    "3": ("███", "  █", " ██", "  █", "███"),
    "4": ("█ █", "█ █", "███", "  █", "  █"),
    "5": ("███", "█  ", "███", "  █", "███"),
    "6": ("███", "█  ", "███", "█ █", "███"),
    "7": ("███", "  █", " █ ", " █ ", " █ "),
    "8": ("███", "█ █", "███", "█ █", "███"),
    "9": ("███", "█ █", "███", "  █", "███"),
    ".": ("   ", "   ", "   ", "   ", " ██"),
    ",": ("   ", "   ", "   ", " ██", " █ "),
    "!": (" █ ", " █ ", " █ ", "   ", " █ "),
    "?": ("███", "  █", " ██", "   ", " █ "),
    "-": ("   ", "   ", "███", "   ", "   "),
    "'": (" █ ", " █ ", "   ", "   ", "   "),
    ":": ("   ", " █ ", "   ", " █ ", "   "),
    " ": ("   ", "   ", "   ", "   ", "   "),
}


def _normalize(text):
    """Convierte acentos a su equivalente ASCII cuando es posible."""
    normalized = unicodedata.normalize("NFKD", text)
    return normalized.encode("ascii", "ignore").decode("ascii").upper()


def _draw_line(text):
    """Convierte una línea de texto en cinco filas de bloques."""
    rows = [""] * 5

    for char in text:
        glyph = _FONT.get(char, _FONT[" "])

        for row_index in range(5):
            if rows[row_index]:
                rows[row_index] += " "

            rows[row_index] += glyph[row_index]

    return rows


def render(text, width, height):
    """Dibuja el texto en bloques, ajustado al espacio disponible."""
    if width <= 0 or height <= 0:
        return []

    text = _normalize(text).strip()

    if not text:
        text = " "

    # Cada carácter ocupa aproximadamente cuatro columnas.
    max_chars = max(1, (width + 1) // 4)

    wrapped_lines = textwrap.wrap(
        text,
        width=max_chars,
        break_long_words=True,
        break_on_hyphens=False,
    ) or [" "]

    rows = []

    for line in wrapped_lines:
        rows.extend(_draw_line(line))
        rows.append("")

    # Conserva las filas más recientes cuando el contenido
    # supera el espacio vertical disponible.
    rows = rows[-height:]

    # Centra el dibujo horizontal y verticalmente.
    centered = [
        line.center(width)[:width]
        for line in rows
    ]

    top_padding = max(0, (height - len(centered)) // 2)
    bottom_padding = max(0, height - len(centered) - top_padding)

    return (
        [" " * width] * top_padding
        + centered
        + [" " * width] * bottom_padding
    )[:height]