# Semana 3 - Comparacion entre Programacion Tradicional y POO

**Nombre completo del estudiante:** Luis Tenorio

## Descripcion

Este proyecto contiene dos soluciones que registran y muestran la informacion basica de una mascota:

- `programacion_tradicional/tradicional.py`: utiliza variables y funciones. Solicita el nombre, la especie y la edad por teclado, valida la edad y muestra el resultado.
- `programacion_poo/mascota.py`: define la clase `Mascota`, sus atributos `nombre`, `especie` y `edad`, y los metodos `mostrar_informacion()` y `hacer_sonido()`.
- `programacion_poo/main.py`: crea dos objetos de la clase `Mascota`, solicita sus datos y ejecuta sus metodos.

## Ejecucion

Desde la raiz del repositorio:

```bash
python "parcial 1 semana 3/programacion_tradicional/tradicional.py"
python "parcial 1 semana 3/programacion_poo/main.py"
```

## Reflexion

En la Programacion Tradicional, los datos se manejan como variables independientes y se procesan mediante funciones. Esta solucion es directa para un problema pequeno, pero puede volverse dificil de mantener cuando aparecen muchos datos o varias mascotas.

En la Programacion Orientada a Objetos, la informacion y los comportamientos relacionados se agrupan en una clase. Cada objeto conserva su propio estado y permite reutilizar metodos, lo que aporta mayor organizacion, encapsulacion y facilidad de extension. Por ello, POO resulta mas adecuada para sistemas que crecen o contienen varias entidades similares.
