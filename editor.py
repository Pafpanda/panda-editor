import argparse
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter


def cargar_imagen(ruta: Path) -> Image.Image:
    if not ruta.exists():
        raise FileNotFoundError(f"No existe el archivo: {ruta}")
    return Image.open(ruta)


def guardar_imagen(img: Image.Image, salida: Path) -> None:
    salida.parent.mkdir(parents=True, exist_ok=True)
    if salida.suffix.lower() in {".jpg", ".jpeg"} and img.mode in {"RGBA", "P"}:
        img = img.convert("RGB")
    img.save(salida)
    print(f"Listo -> {salida} ({img.width}x{img.height})")


def accion_resize(args: argparse.Namespace) -> None:
    with cargar_imagen(Path(args.entrada)) as img:
        resample = Image.Resampling.LANCZOS
        nueva = img.resize((args.ancho, args.alto), resample)
        guardar_imagen(nueva, Path(args.salida))


def accion_brillo(args: argparse.Namespace) -> None:
    with cargar_imagen(Path(args.entrada)) as img:
        nueva = ImageEnhance.Brightness(img).enhance(args.factor)
        guardar_imagen(nueva, Path(args.salida))


def accion_contraste(args: argparse.Namespace) -> None:
    with cargar_imagen(Path(args.entrada)) as img:
        nueva = ImageEnhance.Contrast(img).enhance(args.factor)
        guardar_imagen(nueva, Path(args.salida))


def accion_rotar(args: argparse.Namespace) -> None:
    with cargar_imagen(Path(args.entrada)) as img:
        nueva = img.rotate(-args.grados, expand=True)
        guardar_imagen(nueva, Path(args.salida))


def accion_bn(args: argparse.Namespace) -> None:
    with cargar_imagen(Path(args.entrada)) as img:
        nueva = img.convert("L")
        guardar_imagen(nueva, Path(args.salida))


def accion_desenfoque(args: argparse.Namespace) -> None:
    with cargar_imagen(Path(args.entrada)) as img:
        nueva = img.filter(ImageFilter.GaussianBlur(radius=args.radio))
        guardar_imagen(nueva, Path(args.salida))


def construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Panda Editor - Base CLI")
    sub = parser.add_subparsers(dest="comando", required=True)

    p_resize = sub.add_parser("resize", help="Cambiar tamaño / agrandar")
    p_resize.add_argument("entrada")
    p_resize.add_argument("salida")
    p_resize.add_argument("ancho", type=int)
    p_resize.add_argument("alto", type=int)
    p_resize.set_defaults(func=accion_resize)

    p_brillo = sub.add_parser("brillo", help="Ajustar brillo")
    p_brillo.add_argument("entrada")
    p_brillo.add_argument("salida")
    p_brillo.add_argument("factor", type=float)
    p_brillo.set_defaults(func=accion_brillo)

    p_contraste = sub.add_parser("contraste", help="Ajustar contraste")
    p_contraste.add_argument("entrada")
    p_contraste.add_argument("salida")
    p_contraste.add_argument("factor", type=float)
    p_contraste.set_defaults(func=accion_contraste)

    p_rotar = sub.add_parser("rotar", help="Rotar imagen")
    p_rotar.add_argument("entrada")
    p_rotar.add_argument("salida")
    p_rotar.add_argument("grados", type=float)
    p_rotar.set_defaults(func=accion_rotar)

    p_bn = sub.add_parser("bn", help="Blanco y negro")
    p_bn.add_argument("entrada")
    p_bn.add_argument("salida")
    p_bn.set_defaults(func=accion_bn)

    p_blur = sub.add_parser("blur", help="Desenfoque gaussiano")
    p_blur.add_argument("entrada")
    p_blur.add_argument("salida")
    p_blur.add_argument("radio", type=float)
    p_blur.set_defaults(func=accion_desenfoque)

    return parser


def main() -> None:
    parser = construir_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
