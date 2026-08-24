from django.shortcuts import render

# Datos del CV centralizados. Edita aquí para actualizar la landing.
CV = {
    "nombre": "Sebastián Soto",
    "titulo": "Analista de Ciberseguridad",
    "subtitulo": "eSOC / MSSP · Gestión de Vulnerabilidades y Concientización",
    "perfil": (
        "Profesional orientado a la ciberseguridad defensiva, con experiencia "
        "práctica en gestión de vulnerabilidades y exposición, seguridad de "
        "identidad en Active Directory, integración de plataformas de seguridad "
        "en SIEM y concientización de usuarios. Titulado como Técnico en "
        "Telecomunicaciones y como Ingeniero en Conectividad y Redes "
        "(Duoc UC, 2023), enfocado en el aprendizaje continuo y en la aplicación "
        "de buenas prácticas y marcos de seguridad reconocidos."
    ),
    "contacto": {
        "ciudad": "San Bernardo, Santiago",
        "telefono": "+56 9 3056 8858",
        "email": "sebastian.soto.g18@gmail.com",
        "linkedin_url": "https://www.linkedin.com/in/sebastian-soto-aa7084179",
        "linkedin_texto": "linkedin.com/in/sebastian-soto",
    },
    "idiomas": [
        {"nombre": "Español", "nivel": "Nativo"},
        {"nombre": "Inglés", "nivel": "Intermedio"},
    ],
    "habilidades": [
        "Elaboración de informes técnicos y ejecutivos",
        "Integración de plataformas de seguridad en SIEM (QRadar)",
        "Automatización de tareas y reportería",
        "Análisis y resolución de problemas",
        "Buena comunicación con clientes",
        "Trabajo en equipo y escucha activa",
        "Responsabilidad y compromiso",
        "Aprendizaje continuo",
    ],
    "herramientas": [
        {
            "categoria": "Ciberseguridad",
            "items": (
                "Tenable One (Vulnerability Management, Exposure Management, "
                "Identity Exposure, Cloud Security), SMARTFENSE, Sophos, "
                "Microsoft Defender XDR, QRadar SIEM."
            ),
        },
        {
            "categoria": "Integraciones",
            "items": "QRadar SIEM con Tenable y Sophos.",
        },
        {
            "categoria": "Automatización / Otros",
            "items": "Python (openpyxl, python-docx), n8n, Zabbix.",
        },
        {
            "categoria": "Marcos de referencia",
            "items": "MITRE ATT&CK.",
        },
    ],
    "experiencia": [
        {
            "periodo": "Actualidad",
            "cargo": "Analista de Ciberseguridad — eSOC (SOC / MSSP)",
            "empresa": "Babel Chile · Santiago",
            "detalle": (
                "Operaciones de seguridad y gestión de exposición para diversos "
                "clientes: gestión de vulnerabilidades e identidad con Tenable "
                "One, administración de la plataforma de concientización "
                "SMARTFENSE, análisis de eventos con QRadar SIEM y Microsoft "
                "Defender XDR, y elaboración de informes técnicos y ejecutivos."
            ),
        },
        {
            "periodo": "01/2019 – 08/2019",
            "cargo": "Técnico en Telecomunicaciones",
            "empresa": "Taxco Telecomunicaciones · Providencia, Santiago",
            "detalle": (
                "Instalaciones HFC, instalación de cámaras y soporte técnico en "
                "centrales telefónicas."
            ),
        },
    ],
    "proyectos": [
        {
            "titulo": "Seguridad de identidad (Tenable Identity Exposure)",
            "detalle": (
                "Detección y remediación de exposiciones en Active Directory "
                "mediante Indicadores de Exposición (IoE) e Indicadores de Ataque "
                "(IoA), incluyendo análisis de configuraciones de servicios de "
                "certificados (ADCS)."
            ),
        },
        {
            "titulo": "Gestión de exposición (Tenable Exposure Management)",
            "detalle": (
                "Configuración y automatización de la plataforma e informes "
                "mensuales de exposición; análisis de señales, inventario de "
                "activos y rutas de ataque para priorizar la remediación."
            ),
        },
        {
            "titulo": "Auditoría de seguridad (scripts, DLL y librerías)",
            "detalle": (
                "Auditoría técnica para verificar la seguridad de las plataformas "
                "gestionadas, con análisis, documentación y presentación de un "
                "informe con hallazgos y recomendaciones."
            ),
        },
        {
            "titulo": "Integraciones en SIEM (QRadar)",
            "detalle": (
                "Integración de Tenable y Sophos con QRadar SIEM para centralizar "
                "la detección y el monitoreo de eventos."
            ),
        },
        {
            "titulo": "Concientización de usuarios (SMARTFENSE)",
            "detalle": (
                "Configuración y administración de campañas de phishing/smishing "
                "y módulos formativos para diversos sectores."
            ),
        },
    ],
    "estudios": [
        {
            "periodo": "2020 – 2023",
            "titulo": "Ingeniería en Conectividad y Redes ",
            "institucion": "Instituto Duoc UC — (Titulado-2023)",
        },
        {
            "periodo": "2017 – 2019",
            "titulo": "Técnico en Telecomunicaciones ",
            "institucion": "Instituto Duoc UC — (Titulado-2019)",
        },
        {
            "periodo": "2013 – 2016",
            "titulo": "Educación Media",
            "institucion": "Colegio Domingo Eyzaguirre",
        },
    ],
    "certificaciones": [
        "Certificación Tenable Vulnerability Management",
        "Certificación de Partner SMARTFENSE — Integraciones (2025)",
        "Título de Técnico en Telecomunicaciones",
        "Certificación en instalación de redes HFC",
    ],
}


def index(request):
    return render(request, "landing/index.html", {"cv": CV})
