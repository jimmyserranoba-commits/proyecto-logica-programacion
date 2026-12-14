# El impacto de las nuevas tecnologías en la sociedad: Juego del Ahorcado en Python

## Integrante
- **Jimmy Serrano Baño**

## Fecha
- Diciembre de 2026

## Objetivo del sistema
Desarrollar una aplicación interactiva en consola aplicando fundamentos de lógica de programación, estructuras de control y una arquitectura modular en tres capas, demostrando cómo el diseño de software estructurado permite construir soluciones tecnológicas mantenibles y escalables.

## Entorno de Desarrollo
- **Lenguaje de programación:** Python 3
- **IDE / Editor:** Visual Studio Code
- **Control de versiones:** Git y GitHub

## Arquitectura del Sistema
El software separa sus responsabilidades en tres capas principales:
1. **Capa de Presentación (`src/presentacion/consola.py`):** Gestiona la interacción por consola (captura de letras, visualización de guiones, vidas y reinicio).
2. **Capa de Lógica de Negocio (`src/logica/motor_juego.py`):** Controla las 6 vidas iniciales, valida letras repetidas, comprueba aciertos/fallos y evalúa victoria o derrota.
3. **Capa de Datos (`src/datos/palabras.py`):** Administra el banco de palabras predefinidas y selecciona una palabra al azar.

## Descripción de Funcionalidades
- **Iniciar partida:** Selecciona una palabra aleatoria, la oculta con guiones bajos y asigna 6 vidas iniciales.
- **Ingresar letra:** Valida que se ingrese un solo carácter alfabético, detecta letras repetidas y comprueba si pertenece a la palabra secreta.
- **Consultar estado y vidas:** Muestra en tiempo real los aciertos, letras falladas y vidas restantes.
- **Reiniciar o salir:** Permite comenzar una nueva partida o finalizar el programa al terminar.

## Estructura del Repositorio
```text
├── src/
│   ├── datos/palabras.py
│   ├── logica/motor_juego.py
│   ├── presentacion/consola.py
│   └── main.py
├── Diagramas de flujo y arquitectura (.png / .drawio)
└── README.md
