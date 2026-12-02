# Juego del Ahorcado

## Descripción
Aplicación de consola desarrollada para la asignatura **Lógica de Programación**. Implementa el clásico juego del ahorcado bajo una arquitectura en 3 capas, donde el jugador cuenta con 6 vidas iniciales para adivinar una palabra secreta antes de completar el dibujo del ahorcado.

## Integrante
- **Jimmy Serrano Baño**

## Entorno de Desarrollo
- **Lenguaje de programación:** Python 3
- **IDE / Editor:** Visual Studio Code
- **Control de versiones:** Git y GitHub

## Arquitectura del Sistema
El proyecto está estructurado en tres capas principales:
1. **Capa de Presentación (UI):** Gestiona la entrada y salida de datos por consola (captura de letras, mensajes, guiones y dibujo del ahorcado).
2. **Capa de Lógica de Negocio (Game Engine):** Valida letras repetidas, verifica aciertos o desaciertos, descuenta vidas y evalúa las condiciones de victoria o derrota.
3. **Capa de Datos:** Administra el diccionario de palabras predefinidas, selecciona la palabra secreta al azar y mantiene el estado temporal de la partida.

## Funcionalidades Principales
- **Iniciar partida:** Selección aleatoria de palabra, ocultamiento con guiones bajos y asignación de 6 vidas iniciales.
- **Ingresar letra:** Captura de carácter con validación de letras repetidas y comprobación de pertenencia a la palabra.
- **Consultar estado y vidas:** Visualización de letras acertadas, fallos cometidos, vidas restantes y avance del dibujo.
- **Reiniciar o salir:** Opción para iniciar una nueva partida o cerrar el programa al ganar o perder.

## Estructura del Repositorio
```text
├── docs/
│   └── diagramas/          # Diagramas de flujo de las 4 funcionalidades
├── src/
│   ├── presentacion/       # Capa de Presentación (UI / Consola)
│   ├── logica/             # Capa de Lógica de Negocio (Game Engine)
│   ├── datos/              # Capa de Datos (Diccionario y estado)
│   └── main.py             # Punto de entrada del sistema
└── README.md               # Documentación general del proyecto
