# Programación Orientada a Objetos: Archivo principal de ejecución
from mascota import Mascota


def main():
    print("=== Sistema de Gestión de Mascotas (POO) ===\n")

    # Creación de dos objetos (instancias) de la clase Mascota
    mascota_1 = Mascota("Max", "Perro", 3)
    mascota_2 = Mascota("Luna", "Gato", 2)

    # Ejecución de los métodos para el primer objeto
    mascota_1.mostrar_informacion()
    mascota_1.hacer_sonido()

    # Ejecución de los métodos para el segundo objeto
    mascota_2.mostrar_informacion()
    mascota_2.hacer_sonido()


if __name__ == "__main__":
    main()