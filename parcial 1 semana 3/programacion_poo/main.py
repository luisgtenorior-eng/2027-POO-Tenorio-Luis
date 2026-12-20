from mascota import Mascota


def pedir_mascota(numero):
    """Solicita los datos necesarios para crear una mascota."""
    print(f"\nDatos de la mascota {numero}")
    nombre = input("Nombre: ").strip()
    especie = input("Especie: ").strip()

    while True:
        try:
            edad = int(input("Edad: ").strip())
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingrese una edad valida en numeros.")

    return Mascota(nombre, especie, edad)


print("Sistema de mascotas con Programacion Orientada a Objetos")

# Se crean dos objetos de la clase Mascota.
mascota_uno = pedir_mascota(1)
mascota_dos = pedir_mascota(2)

# Cada objeto ejecuta sus propios metodos.
mascota_uno.mostrar_informacion()
print(f"Sonido: {mascota_uno.hacer_sonido()}")

mascota_dos.mostrar_informacion()
print(f"Sonido: {mascota_dos.hacer_sonido()}")
