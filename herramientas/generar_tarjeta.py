
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

import qrcode
import qrcode.image.svg


# =====================================
# CONFIGURACION DE MARCA PROFESIONAL
# =====================================

BASE = Path(__file__).resolve().parent.parent

CARPETA_TARJETA = BASE / "tarjeta"

CARPETA_TARJETA.mkdir(exist_ok=True)

PORTAFOLIO = (
    "https://alvaradoalbertoa-eng.github.io/"
    "marca-profesional/"
)

NOMBRE = "Alberto A. Alvarado A"

TELEFONO = "+50760708150"

CORREO = "alvaradoalbertoa@gmail.com"

AZUL_MARINO = "#142B40"

DORADO = "#C5A36B"

BLANCO = "#FFFFFF"

FOTOGRAFIA = BASE / "imagenes" / "perfil.jpg"

LOGOTIPO = BASE / "imagenes" / "logo-aaaa.png"

# =====================================
# GENERAR CODIGO QR
# =====================================

def generar_qr():

    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=20,
        border=4
    )

    qr.add_data(PORTAFOLIO)

    qr.make(fit=True)

    imagen = qr.make_image(
        fill_color=AZUL_MARINO,
        back_color=BLANCO
    )

    ruta_png = CARPETA_TARJETA / "qr-portafolio.png"

    imagen.save(ruta_png)

    imagen_svg = qrcode.make(
        PORTAFOLIO,
        image_factory=qrcode.image.svg.SvgPathImage,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        border=4
    )

    ruta_svg = CARPETA_TARJETA / "qr-portafolio.svg"

    imagen_svg.save(ruta_svg)

    print("Codigo QR generado correctamente.")

    print(f"PNG: {ruta_png}")

    print(f"SVG: {ruta_svg}")

    print(f"Destino: {PORTAFOLIO}")


# =====================================
# CONFIGURACION DE TIPOGRAFIA
# =====================================

def obtener_fuente(tamano, negrita=False):

    nombre = "arialbd.ttf" if negrita else "arial.ttf"

    ruta = Path("C:/Windows/Fonts") / nombre

    return ImageFont.truetype(
        str(ruta),
        tamano
    )


# =====================================
# GENERAR TARJETA HORIZONTAL
# =====================================

def generar_tarjeta_horizontal():

    ancho = 1080
    alto = 600

    # Crear lienzo principal

    tarjeta = Image.new(
        "RGB",
        (ancho, alto),
        AZUL_MARINO
    )

    dibujo = ImageDraw.Draw(tarjeta)

    # Marco exterior dorado

    dibujo.rounded_rectangle(
        (15, 15, 1065, 585),
        radius=18,
        outline=DORADO,
        width=3
    )

    # =================================
    # FOTOGRAFIA PROFESIONAL
    # =================================

    foto = Image.open(FOTOGRAFIA)

    foto = ImageOps.exif_transpose(foto)

    foto = ImageOps.fit(
        foto.convert("RGB"),
        (270, 350),
        method=Image.Resampling.LANCZOS,
        centering=(0.5, 0.4)
    )

    mascara = Image.new("L", (270, 350), 0)

    ImageDraw.Draw(mascara).rounded_rectangle(
        (0, 0, 269, 349),
        radius=15,
        fill=255
    )

    tarjeta.paste(
        foto,
        (45, 45),
        mascara
    )

    dibujo.rounded_rectangle(
        (43, 43, 316, 396),
        radius=16,
        outline=DORADO,
        width=3
    )

    # =================================
    # LOGOTIPO AAAA
    # =================================

    logo = Image.open(LOGOTIPO).convert("RGBA")

    limites = logo.getbbox()

    if limites:
        logo = logo.crop(limites)

    logo.thumbnail(
        (210, 80),
        Image.Resampling.LANCZOS
    )

    tarjeta.paste(
        logo,
        (345, 40),
        logo
    )

    # =================================
    # IDENTIDAD PROFESIONAL
    # =================================

    dibujo.text(
        (345, 135),
        NOMBRE.upper(),
        font=obtener_fuente(43, True),
        fill=BLANCO
    )

    dibujo.text(
        (345, 190),
        "GESTIÓN · ESTRATEGIA · INNOVACIÓN",
        font=obtener_fuente(21, True),
        fill=DORADO
    )

    dibujo.line(
        (345, 230, 1030, 230),
        fill=DORADO,
        width=2
    )

    dibujo.multiline_text(
        (345, 250),
        "Gestión Comercial, Desarrollo de\n"
        "Negocios y Soluciones Tecnológicas.",
        font=obtener_fuente(27),
        fill=BLANCO,
        spacing=8
    )

    # =================================
    # INFORMACION DE CONTACTO
    # =================================

    dibujo.text(
        (345, 350),
        "+507 6070-8150",
        font=obtener_fuente(25, True),
        fill=BLANCO
    )

    dibujo.text(
        (345, 390),
        CORREO,
        font=obtener_fuente(23),
        fill=BLANCO
    )

    dibujo.text(
        (345, 430),
        "Aguadulce, Cocle, Panamá",
        font=obtener_fuente(23),
        fill=DORADO
    )

    # =================================
    # CODIGO QR FUNCIONAL
    # =================================

    qr = Image.open(
        CARPETA_TARJETA / "qr-portafolio.png"
    ).convert("RGB")

    qr = qr.resize(
        (200, 200),
        Image.Resampling.NEAREST
    )

    tarjeta.paste(
        qr,
        (830, 310)
    )

    dibujo.text(
        (930, 520),
        "Mi portafolio",
        font=obtener_fuente(18, True),
        fill=DORADO,
        anchor="mt"
    )

    # =================================
    # LEMA PROFESIONAL
    # =================================

    dibujo.line(
        (45, 550, 1030, 550),
        fill=DORADO,
        width=2
    )

    dibujo.text(
        (540, 568),
        "Transformando necesidades en soluciones "
        "y oportunidades en resultados.",
        font=obtener_fuente(19),
        fill=DORADO,
        anchor="mm"
    )

    # =================================
    # GUARDAR TARJETA
    # =================================

    ruta = (
        CARPETA_TARJETA /
        "tarjeta-profesional.png"
    )

    tarjeta.save(
        ruta,
        format="PNG",
        optimize=True
    )

    print("Tarjeta horizontal generada correctamente.")

    print(f"Archivo: {ruta}")

    print(f"Resolucion: {ancho} x {alto} pixeles")


# =====================================
# GENERAR TARJETA VERTICAL AAAA
# =====================================

def generar_tarjeta_vertical():

    ancho = 1080
    alto = 1920

    tarjeta = Image.new(
        "RGB",
        (ancho, alto),
        AZUL_MARINO
    )

    dibujo = ImageDraw.Draw(tarjeta)

    # Marco corporativo

    dibujo.rounded_rectangle(
        (25, 25, 1055, 1895),
        radius=30,
        outline=DORADO,
        width=4
    )

    # =================================
    # LOGOTIPO AAAA
    # =================================

    logo = Image.open(LOGOTIPO).convert("RGBA")

    limites = logo.getbbox()

    if limites:
        logo = logo.crop(limites)

    logo.thumbnail(
        (400, 145),
        Image.Resampling.LANCZOS
    )

    tarjeta.paste(
        logo,
        ((ancho - logo.width) // 2, 80),
        logo
    )

    # =================================
    # FOTOGRAFIA PROFESIONAL
    # =================================

    foto = Image.open(FOTOGRAFIA)

    foto = ImageOps.exif_transpose(foto)

    foto = ImageOps.fit(
        foto.convert("RGB"),
        (450, 570),
        method=Image.Resampling.LANCZOS,
        centering=(0.5, 0.4)
    )

    mascara = Image.new("L", (450, 570), 0)

    ImageDraw.Draw(mascara).rounded_rectangle(
        (0, 0, 449, 569),
        radius=25,
        fill=255
    )

    tarjeta.paste(
        foto,
        (315, 260),
        mascara
    )

    dibujo.rounded_rectangle(
        (312, 257, 768, 833),
        radius=27,
        outline=DORADO,
        width=4
    )

    # =================================
    # IDENTIDAD PROFESIONAL
    # =================================

    dibujo.text(
        (540, 880),
        NOMBRE.upper(),
        font=obtener_fuente(52, True),
        fill=BLANCO,
        anchor="mm"
    )

    dibujo.text(
        (540, 945),
        "GESTIÓN · ESTRATEGIA · INNOVACIÓN",
        font=obtener_fuente(29, True),
        fill=DORADO,
        anchor="mm"
    )

    dibujo.line(
        (80, 990, 1000, 990),
        fill=DORADO,
        width=3
    )

    dibujo.multiline_text(
        (540, 1025),
        "Gestión Comercial,\n"
        "Desarrollo de Negocios y\n"
        "Soluciones Tecnológicas.",
        font=obtener_fuente(38),
        fill=BLANCO,
        spacing=12,
        align="center",
        anchor="ma"
    )


    # =================================
    # INFORMACION DE CONTACTO
    # =================================

    dibujo.text(
        (540, 1220),
        "+507 6070-8150",
        font=obtener_fuente(40, True),
        fill=BLANCO,
        anchor="mm"
    )

    dibujo.text(
        (540, 1280),
        CORREO,
        font=obtener_fuente(34),
        fill=BLANCO,
        anchor="mm"
    )

    dibujo.text(
        (540, 1335),
        "Aguadulce, Coclé, Panamá",
        font=obtener_fuente(32),
        fill=DORADO,
        anchor="mm"
    )

    # =================================
    # CODIGO QR FUNCIONAL
    # =================================

    qr = Image.open(
        CARPETA_TARJETA / "qr-portafolio.png"
    ).convert("RGB")

    # Conservar modulos QR completos

    modulos = qr.width // 20

    escala = max(1, 300 // modulos)

    lado_qr = modulos * escala

    qr = qr.resize(
        (lado_qr, lado_qr),
        Image.Resampling.NEAREST
    )

    tarjeta.paste(
        qr,
        ((ancho - lado_qr) // 2, 1390)
    )

    dibujo.text(
        (540, 1730),
        "Escanea mi portafolio",
        font=obtener_fuente(30, True),
        fill=DORADO,
        anchor="mm"
    )

    # =================================
    # ESLOGAN PROFESIONAL
    # =================================

    dibujo.line(
        (80, 1780, 1000, 1780),
        fill=DORADO,
        width=2
    )

    dibujo.multiline_text(
        (540, 1810),
        "Transformando necesidades en soluciones\n"
        "y oportunidades en resultados.",
        font=obtener_fuente(28),
        fill=DORADO,
        align="center",
        spacing=8,
        anchor="ma"
    )

    # =================================
    # GUARDAR TARJETA VERTICAL
    # =================================

    ruta = CARPETA_TARJETA / "tarjeta-vertical.png"

    tarjeta.save(
        ruta,
        format="PNG",
        optimize=True
    )

    print("Tarjeta vertical generada correctamente.")
    print(f"Archivo: {ruta}")
    print(f"Resolucion: {ancho} x {alto}")



# =====================================
# GENERAR TARJETA PDF PARA IMPRESION
# =====================================

def generar_tarjeta_pdf():

    # Dimensiones fisicas de la tarjeta

    ancho = 90 * mm
    alto = 50 * mm

    # Archivo de imagen original

    imagen = (
        CARPETA_TARJETA /
        "tarjeta-profesional.png"
    )

    # Verificar existencia de la imagen

    if not imagen.exists():

        raise FileNotFoundError(
            "No se encuentra la tarjeta horizontal."
        )

    # Archivo PDF de salida

    ruta = (
        CARPETA_TARJETA /
        "tarjeta-impresion.pdf"
    )

    # Crear documento PDF

    documento = canvas.Canvas(
        str(ruta),
        pagesize=(ancho, alto)
    )

    # Metadatos del documento

    documento.setTitle(
        "Tarjeta Profesional AAAA"
    )

    documento.setAuthor(NOMBRE)

    documento.setSubject(
        "Gestion, Estrategia e Innovacion"
    )

    # Incorporar tarjeta horizontal

    documento.drawImage(
        str(imagen),
        0,
        0,
        width=ancho,
        height=alto
    )

    # Finalizar documento

    documento.showPage()

    documento.save()

    print("Tarjeta PDF generada correctamente.")
    print(f"Archivo: {ruta}")
    print("Dimensiones: 90 x 50 mm")


# =====================================
# GENERAR CONTACTO DIGITAL VCARD
# =====================================

def generar_vcard():

    ruta = CARPETA_TARJETA / "contacto.vcf"

    # Estructura del contacto electronico

    datos = [
        "BEGIN:VCARD",
        "VERSION:3.0",
        "N:Alvarado A.;Alberto A.;;;",
        f"FN:{NOMBRE}",
        "ORG:Marca Profesional AAAA",
        "TITLE:Gestion Comercial y Soluciones Tecnologicas",
        f"TEL;TYPE=CELL:{TELEFONO}",
        f"EMAIL;TYPE=INTERNET:{CORREO}",
        "ADR;TYPE=WORK:;;;"
        "Aguadulce;Coclé;;Panamá",
        f"URL:{PORTAFOLIO}",
        "NOTE:Gestión - Estrategia - Innovación",
        "END:VCARD"
    ]

    # Convertir la lista en texto

    contenido = "\r\n".join(datos) + "\r\n"

    # Guardar archivo en formato UTF-8

    with open(
        ruta,
        "w",
        encoding="utf-8",
        newline=""
    ) as archivo:

        archivo.write(contenido)

    print("Contacto digital generado correctamente.")
    print(f"Archivo: {ruta}")




# =====================================
# PROGRAMA PRINCIPAL
# =====================================

if __name__ == "__main__":

    generar_qr()

    generar_tarjeta_horizontal()

    generar_tarjeta_vertical()

    generar_tarjeta_pdf()

    generar_vcard()

    print("Proceso finalizado correctamente.")


