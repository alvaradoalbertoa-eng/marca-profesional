
# Marca Profesional Alberto Alvarado

Portafolio web profesional orientado al desarrollo de
oportunidades laborales y empresariales en Panamá.

## Áreas profesionales

- Gestión comercial y desarrollo de negocios.
- Dirección gerencial y operaciones.
- Consultoría tecnológica y transformación digital.

## Tecnologías utilizadas

- HTML5
- CSS3
- JavaScript
- Git
- GitHub Pages

## Ejecución local

Ejecutar desde la carpeta principal:

    py -m http.server 8000

Abrir http://localhost:8000 en el navegador.

## Autor

Alberto Alvarado

## Estado

Versión 1.0 - Desarrollo inicial.



## Versión 1.3 - Identidad corporativa AAAA

Fecha: 1 de diciembre de 2026

### Nuevas funcionalidades

- Identidad corporativa AAAA.
- Logotipo profesional con fondo transparente.
- Tarjeta profesional horizontal de 1080 x 600 px.
- Tarjeta vertical de 1080 x 1920 px.
- Tarjeta PDF para impresión de 90 x 50 mm.
- Código QR en formatos PNG y SVG.
- Contacto digital vCard 3.0.
- Tarjeta web interactiva y adaptable a móviles.
- Integración con WhatsApp, llamadas y correo.
- Automatización de recursos mediante Python.

### Tecnologías utilizadas

- Python
- Pillow
- ReportLab
- QRCode
- HTML5
- CSS3
- Git
- GitHub Pages

### Generación de recursos

Instalar las dependencias:

    py -m pip install "qrcode[pil]" pillow reportlab

Ejecutar el generador:

    py herramientas/generar_tarjeta.py
