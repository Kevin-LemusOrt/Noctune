import textwrap

UNSUPPORTED_MESSAGE = [
    "Lamentablemente, este alfabeto todavía",
    "no está disponible en el modo de bloques.",
    "",
    "¡Las sugerencias y contribuciones son",
    "bienvenidas para incorporar nuevos",
    "alfabetos a Noctune!",
]

from ui.visualizers.Alfabetos.registry import (
    get_glyph,
    normalize_text,
)


def _draw_line(
    text,
    cursor_position=None,
    cursor_visible=True,
):
    """Convierte una línea de texto en cinco filas de bloques."""

    rows = [""] * 5

    def draw_cursor():
        for row_index in range(5):
            rows[row_index] += " "
            rows[row_index] += "█" if cursor_visible else " "

    for index, char in enumerate(text):

        if cursor_position == index:
            draw_cursor()

        glyph = get_glyph(char)
        glyph_width = max(len(row) for row in glyph)

        for row_index in range(5):
            if rows[row_index]:
                rows[row_index] += " "

            rows[row_index] += glyph[row_index].ljust(glyph_width)

    if cursor_position == len(text):
        draw_cursor()

    return rows


def render(
    text,
    width,
    height,
    visible_characters=None,
    cursor_visible=True,
):

    # Detectar caracteres que no tienen un glifo disponible.
    if any(
        get_glyph(char) is None
        for char in text
        if not char.isspace()
    ):
        return [
            line[:width].center(width)
            for line in UNSUPPORTED_MESSAGE[:height]
        ] + [" " * width] * max(
            0,
            height - len(UNSUPPORTED_MESSAGE),
        )
    
    """Dibuja el texto en bloques, ajustado al espacio disponible."""

    if width <= 0 or height <= 0:
        return []

    text = normalize_text(text).strip()

    if not text:
        text = " "

    max_chars = max(1, (width + 1) // 4)

    wrapped_lines = textwrap.wrap(
        text,
        width=max_chars,
        break_long_words=True,
        break_on_hyphens=False,
    ) or [" "]

    rows = []
    character_offset = 0

    for line in wrapped_lines:

        # No dibujar líneas que todavía no han comenzado a revelarse.
        if (
            visible_characters is not None
            and character_offset > visible_characters
        ):
            break

        if visible_characters is None:
            visible_line = line
            cursor_position = None

        else:
            line_visible = max(
                0,
                min(
                    len(line),
                    visible_characters - character_offset,
                ),
            )

            visible_line = line[:line_visible]

            # El cursor solo pertenece a la línea que se está escribiendo.
            if (
                character_offset
                <= visible_characters
                <= character_offset + len(line)
            ):
                cursor_position = line_visible
            else:
                cursor_position = None

        line_rows = _draw_line(
            visible_line,
            cursor_position=cursor_position,
            cursor_visible=cursor_visible,
        )

        # Centrado horizontal.
        for row in line_rows:
            row = row[:width]
            left_padding = max(0, (width - len(row)) // 2)

            rows.append(
                (" " * left_padding + row).ljust(width)
            )

        rows.append(" " * width)

        character_offset += len(line) + 1

    # Conservar las filas más recientes cuando se exceda la altura.
    rows = rows[-height:]

    # Centrar verticalmente el contenido disponible.
    top_padding = max(0, (height - len(rows)) // 2)
    bottom_padding = max(0, height - len(rows) - top_padding)

    return (
        [" " * width] * top_padding
        + rows
        + [" " * width] * bottom_padding
    )[:height]