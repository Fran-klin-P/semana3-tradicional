# Programación Orientada a Objetos: Definición de la clase Mascota

class Mascota:
    """
    Clase que representa a una mascota mediante abstracción,
    encapsulando sus atributos y comportamientos.
    """

    def __init__(self, nombre, especie, edad):
        """
        Constructor de la clase. Inicializa los atributos de la mascota.
        """
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra de forma organizada los datos del objeto Mascota."""
        print("--- Información de la Mascota ---")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} año(s)")

    def hacer_sonido(self):
        """Simula el sonido característico según la especie de la mascota."""
        especie_lower = self.especie.lower()
        if especie_lower == "perro":
            sonido = "¡Guau, guau!"
        elif especie_lower == "gato":
            sonido = "¡Miau, miau!"
        elif especie_lower in ("ave", "pájaro", "pajaro", "loro"):
            sonido = "¡Pío, pío!"
        else:
            sonido = "Hace un sonido característico."
        print(f"Sonido  : {self.nombre} dice: {sonido}")
        print("---------------------------------\n")