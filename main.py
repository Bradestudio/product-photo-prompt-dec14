import os

TEXT = (
    "FORMULA (swap only [PRODUCT]): \"Studio e-commerce photo of "
    "[PRODUCT: material, colour, size], hero item centred, "
    "[ANGLE: 45-degree three-quarter, eye-level], [LENS: 85mm, f/8, "
    "tack-sharp], on [BACKGROUND: seamless matte-white sweep], "
    "[LIGHT: big softbox upper-left, white fill card right, soft "
    "contact shadow], [STYLE: clean minimal commercial, true colour, "
    "crisp label], square crop, no props, hands, text or watermark.\"\n"
)

TEXT += (
    "EXAMPLE: \"Studio e-commerce photo of a matte sage ceramic mug, "
    "350ml, hero item centred, 45-degree three-quarter, "
    "eye-level, 85mm, f/8, tack-sharp, on a seamless matte-white "
    "sweep, big softbox upper-left, white fill card right, soft "
    "contact shadow, clean minimal commercial, true colour, crisp "
    "glaze, square crop, no props, hands, text or watermark.\""
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
