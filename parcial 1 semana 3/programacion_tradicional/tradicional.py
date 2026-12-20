# Programa tradicional: registra una mascota usando variables y funciones.


def registrar_mascota():
    """Solicita y devuelve los datos basicos de una mascota."""
    nombre = input("Nombre de la mascota: ").strip()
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

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra la informacion registrada de forma organizada."""
    print("\nInformacion de la mascota")
    print("-" * 27)
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} ano(s)")


print("Sistema de registro de mascotas")
mascota = registrar_mascota()
mostrar_informacion(*mascota)
