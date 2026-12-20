# Programación Tradicional: Sistema básico de gestión de mascotas
# En este enfoque se utilizan únicamente variables y funciones (sin clases ni objetos).

def registrar_mascota():
    """Solicita los datos de la mascota por teclado y los retorna."""
    print("=== Registro de Mascota (Programación Tradicional) ===")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. Perro, Gato, Ave): ")
    
    # Validación sencilla para asegurar que la edad sea un número entero
    while True:
        try:
            edad = int(input("Ingrese la edad en años: "))
            if edad >= 0:
                break
            else:
                print("La edad no puede ser negativa. Intente nuevamente.")
        except ValueError:
            print("Por favor, ingrese un número válido para la edad.")
            
    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra en pantalla la información registrada de forma organizada."""
    print("\n--- Información de la Mascota ---")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} año(s)")
    print("---------------------------------\n")


def main():
    """Función principal que coordina el flujo del programa."""
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


# Punto de entrada del programa
if __name__ == "__main__":
    main()