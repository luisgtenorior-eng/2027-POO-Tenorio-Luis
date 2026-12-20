class Mascota:
    """Representa una mascota y sus datos basicos."""

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los atributos de la mascota."""
        print("\nInformacion de la mascota")
        print("-" * 27)
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} ano(s)")

    def hacer_sonido(self):
        """Devuelve un sonido representativo segun la especie."""
        especie = self.especie.lower()

        if especie == "perro":
            return "Guau guau"
        if especie == "gato":
            return "Miau"
        if especie == "ave" or especie == "pajaro":
            return "Pio pio"
        return "La mascota hace un sonido"
