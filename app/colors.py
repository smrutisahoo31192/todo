import re

DEFAULT_COLOR_CODE = "#3b82f6"

COLOR_CODE_PATTERN = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def validate_color_code(value: str) -> str:
    """Strip surrounding whitespace and validate a hex color code."""
    color_code = value.strip()
    if not COLOR_CODE_PATTERN.fullmatch(color_code):
        raise ValueError("color_code must be a hex color code such as #fff or #3b82f6")
    return color_code
