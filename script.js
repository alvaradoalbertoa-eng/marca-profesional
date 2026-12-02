
const menuButton = document.getElementById("menu-btn");
const menu = document.getElementById("menu");

function closeMenu() {
    menu.classList.remove("active");
    menuButton.setAttribute("aria-expanded", "false");
    menuButton.setAttribute("aria-label", "Abrir menú");
}

menuButton.addEventListener("click", () => {
    const isOpen = menu.classList.toggle("active");

    menuButton.setAttribute("aria-expanded", String(isOpen));
    menuButton.setAttribute(
        "aria-label",
        isOpen ? "Cerrar menú" : "Abrir menú"
    );
});

document.querySelectorAll("#menu a").forEach(link => {
    link.addEventListener("click", closeMenu);
});

document.addEventListener("keydown", event => {
    if (event.key === "Escape") {
        closeMenu();
    }
});

document.getElementById("year").textContent =
    new Date().getFullYear();



// ==========================================
// VERSION 1.2 - CERTIFICADOS PROFESIONALES
// ==========================================

document.addEventListener("DOMContentLoaded", () => {

    const certificados = [

        {
            titulo: "Introducción al TOGAF 9.1",
            institucion: "Instituto de Tecnología e Innovación / AIG",
            anio: "2018",
            categoria: "arquitectura",
            archivo: "03-togaf-9-1.pdf"
        },

        {
            titulo: "Gestión de Seguridad de la Información ISO/IEC 17799",
            institucion: "Ibercalidad Ingenieros",
            anio: "2004",
            categoria: "seguridad",
            archivo: "06-seguridad-iso-17799.pdf"
        },

        {
            titulo: "System and Database Administration: Adaptive Server V12.0",
            institucion: "Cibernética / Sybase",
            anio: "2001",
            categoria: "desarrollo",
            archivo: "12-administracion-sybase.pdf"
        },

        {
            titulo: "VI Simposium de Auditoría de Sistemas",
            institucion: "Universidad Tecnológica de Panamá",
            anio: "2000",
            categoria: "seguridad",
            archivo: "13-auditoria-sistemas.pdf"
        },

        {
            titulo: "Conociendo mi Estilo de Supervisión",
            institucion: "SABER de Panamá / Generali",
            anio: "2004",
            categoria: "gestion",
            archivo: "07-estilo-supervision.pdf"
        },

        {
            titulo: "Excelencia en el Servicio al Cliente",
            institucion: "SABER de Panamá / Generali",
            anio: "2006",
            categoria: "gestion",
            archivo: "05-excelencia-servicio-cliente.pdf"
        },

        {
            titulo: "UNIX Essentials — Solaris 9",
            institucion: "Sun Microsystems / SSA Servicios",
            anio: "",
            categoria: "infraestructura",
            archivo: "01-unix-solaris-9.pdf"
        },

        {
            titulo: "Linux Network Infrastructure",
            institucion: "SCO / Caldera",
            anio: "",
            categoria: "infraestructura",
            archivo: "02-linux-network-infrastructure.pdf"
        },

        {
            titulo: "Entrenamiento Básico de Communication Manager — Avaya",
            institucion: "ECOMSA Telecomunicaciones",
            anio: "2008",
            categoria: "infraestructura",
            archivo: "04-avaya-communication-manager.pdf"
        },

        {
            titulo: "Mastering Microsoft Visual Basic 6 Fundamentals",
            institucion: "Microsoft / New Horizons",
            anio: "2001",
            categoria: "desarrollo",
            archivo: "08-visual-basic-6.pdf"
        },

        {
            titulo: "Data Modeling with Power Designer V7.0",
            institucion: "Cibernética / Sybase",
            anio: "2001",
            categoria: "desarrollo",
            archivo: "09-data-modeling-power-designer.pdf"
        },

        {
            titulo: "Introducción a SQL",
            institucion: "Cibernética / Sybase",
            anio: "2001",
            categoria: "desarrollo",
            archivo: "10-introduccion-sql.pdf"
        },

        {
            titulo: "Fast Track to Sybase V12.0",
            institucion: "Cibernética / Sybase",
            anio: "2001",
            categoria: "desarrollo",
            archivo: "11-fast-track-sybase.pdf"
        },

        {
            titulo: "Colaboración Office 2000",
            institucion: "Microsoft / New Horizons",
            anio: "1999",
            categoria: "desarrollo",
            archivo: "14-colaboracion-office-2000.pdf"
        }

    ];

    // Configuracion de categorias

    const categorias = {

        arquitectura: {
            nombre: "Arquitectura empresarial",
            icono: "◇"
        },

        seguridad: {
            nombre: "Seguridad y auditoría",
            icono: "⬡"
        },

        desarrollo: {
            nombre: "Bases de datos y desarrollo",
            icono: "▤"
        },

        infraestructura: {
            nombre: "Infraestructura",
            icono: "▦"
        },

        gestion: {
            nombre: "Liderazgo y servicio",
            icono: "★"
        }

    };

    const grid = document.getElementById(
        "certificate-grid"
    );

    const contador = document.getElementById(
        "certificate-count"
    );

    const filtros = document.querySelectorAll(
        ".cert-filter"
    );

    if (!grid || !contador) return;

    // Generar tarjetas dinamicamente

    function mostrarCertificados(filtro = "todos") {

        const seleccionados = certificados.filter(
            certificado =>
                filtro === "todos" ||
                certificado.categoria === filtro
        );

        grid.innerHTML = "";

        seleccionados.forEach(certificado => {

            const categoria =
                categorias[certificado.categoria];

            const tarjeta =
                document.createElement("article");

            tarjeta.className = "certificate-card";

            tarjeta.innerHTML = `
                <div class="certificate-icon"
                     aria-hidden="true">
                    ${categoria.icono}
                </div>

                <div class="certificate-category">
                    ${categoria.nombre}
                </div>

                <h3>${certificado.titulo}</h3>

                <p class="certificate-institution">
                    ${certificado.institucion}
                </p>

                <p class="certificate-year">
                    ${certificado.anio || "Año no indicado"}
                </p>

                <a class="certificate-link"
                   href="certificados/${certificado.archivo}"
                   target="_blank"
                   rel="noopener noreferrer">
                    Ver certificado PDF
                </a>
            `;

            grid.appendChild(tarjeta);

        });

        contador.textContent =
            `Mostrando ${seleccionados.length} de ` +
            `${certificados.length} certificados`;

    }

    // Activar filtros

    filtros.forEach(boton => {

        boton.addEventListener("click", () => {

            filtros.forEach(item => {

                item.classList.remove("active");

                item.setAttribute(
                    "aria-pressed", "false"
                );

            });

            boton.classList.add("active");

            boton.setAttribute(
                "aria-pressed", "true"
            );

            mostrarCertificados(
                boton.dataset.filter
            );

        });

    });

    // Carga inicial

    mostrarCertificados();

});


// ========================================
// V1.4 - Navegación interactiva
// ========================================

document.addEventListener("DOMContentLoaded", () => {

    const ids = [
        "perfiles",
        "experiencia",
        "formacion",
        "certificados",
        "proyectos",
        "contacto"
    ];

    const secciones = ids
        .map(id => document.getElementById(id))
        .filter(Boolean);

    const menu = document.querySelectorAll(
        'header nav ul a[href^="#"]'
    );

    let seccionActiva = null;

    function cerrarSecciones() {
        secciones.forEach(seccion => {
            seccion.hidden = true;
        });

        seccionActiva = null;
    }

    function actualizarMenu(id) {
        menu.forEach(enlace => {
            const activo =
                enlace.getAttribute("href") === "#" + id;

            enlace.classList.toggle(
                "menu-activo", activo
            );

            if (activo) {
                enlace.setAttribute(
                    "aria-current", "location"
                );
            } else {
                enlace.removeAttribute("aria-current");
            }
        });
    }

    function mostrarSeccion(id, alternar = true) {

        const estabaAbierta = seccionActiva === id;

        cerrarSecciones();

        if (id === "inicio" ||
            (alternar && estabaAbierta)) {

            actualizarMenu("inicio");

            window.scrollTo({
                top: 0,
                behavior: "smooth"
            });

            return;
        }

        const seccion = document.getElementById(id);

        if (seccion && ids.includes(id)) {

            seccion.hidden = false;
            seccionActiva = id;

            actualizarMenu(id);

            seccion.scrollIntoView({
                behavior: "smooth",
                block: "start"
            });
        }
    }

    // Estado inicial
    cerrarSecciones();
    actualizarMenu("inicio");

    // Control de enlaces internos
    document.querySelectorAll('a[href^="#"]')
        .forEach(enlace => {

            const id = enlace
                .getAttribute("href")
                .substring(1);

            if (id === "inicio" || ids.includes(id)) {

                enlace.addEventListener("click", evento => {

                    evento.preventDefault();

                    const desdeMenu = enlace.closest(
                        "header nav ul"
                    ) !== null;

                    mostrarSeccion(id, desdeMenu);
                });
            }
        });

    // Permitir acceso directo mediante URL
    const destino = window.location.hash.substring(1);

    if (ids.includes(destino)) {
        mostrarSeccion(destino, false);
    }

});
