# Taller Práctico – Semana 3: Programación Tradicional vs. Programación Orientada a Objetos (POO)

**Estudiante:** Franklin Mauricio Peralta Neira  
**Asignatura:** Programación Orientada a Objetos (UEA)

## Descripción del proyecto

Este repositorio contiene dos soluciones en Python que resuelven el mismo problema: **registrar y mostrar la información básica de una mascota** (nombre, especie y edad), aplicando dos paradigmas distintos:

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):**  
   Resuelve el problema utilizando únicamente variables y funciones independientes. Los datos se solicitan mediante teclado, se validan y se muestran en pantalla de forma organizada, sin hacer uso de clases ni objetos.

2. **Programación Orientada a Objetos (`programacion_poo/`):**  
   Divide la solución en dos archivos:
   - `mascota.py`: Define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`.
   - `main.py`: Importa la clase, crea dos objetos (`Max` y `Luna`) y ejecuta sus métodos.

## Estructura del repositorio

```text
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
