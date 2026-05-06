# El Legado del Faraón - Yu-Gi-Oh!

Aplicación web desarrollada con [Reflex](https://reflex.dev), un framework que permite crear páginas web completas usando solo Python.

## Descripción

Página web interactiva con temática de Yu-Gi-Oh! donde puedes invocar cartas aleatorias del Faraón Atem. Cada invocación muestra la carta con su imagen, tipo, ATK, DEF y descripción, además de un sistema de puntos de vida (LP).

## Requisitos

- Python 3.10
- Poetry

## Instalar Poetry

**Windows:**
```powershell
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | python -
```

**macOS/Linux:**
```bash
curl -sSL https://install.python-poetry.org | python3 -
```

## Instrucciones de instalación

**1. Clonar el repositorio:**
```bash
git clone https://github.com/TU_USUARIO/mi-primera-pagina-reflex.git
cd mi-primera-pagina-reflex
```

**2. Instalar dependencias:**
```bash
poetry install
```

**3. Activar el entorno virtual:**
```bash
poetry shell
```

**4. Inicializar Reflex:**
```bash
reflex init
```

**5. Ejecutar la aplicación:**
```bash
reflex run
```

**6. Abrir en el navegador:** http://localhost:3000

## Funcionalidades

- Título principal
- Texto de bienvenida
- Botón interactivo que invoca cartas aleatorias
- Sistema de puntos de vida (LP)
- Contador de invocaciones
- Imágenes reales de las cartas

## Tecnologías

- [Reflex](https://reflex.dev) — Framework web en Python puro
- [Poetry](https://python-poetry.org) — Gestor de dependencias
- Python 3.10