![Andrés Barrios · Python, automatización y herramientas de consola](./portada.svg)

## Hola, soy Andrés 👋

Me gusta resolver problemas cotidianos con Python. Aquí puedes probar cómo repartir una cuenta sin perder un peso o encontrar un espacio libre entre reuniones.

### Proyectos

| Proyecto | Qué puedes hacer | Conceptos |
| --- | --- | --- |
| [Reparto](./reparto/) | Liquidar gastos entre amigos | Aritmética entera y saldos |
| [Turnos](./turnos/) | Encontrar tiempo libre en una jornada | Ordenación y unión de intervalos |
| [Software FJ](https://github.com/AndresBarriosProgramacion26/SOFTWARE_FJ/tree/main) | Gestionar clientes, servicios y reservas | Objetos, excepciones y registros |

### Pruébalos en tu terminal

Con Git y Python 3.11, sin instalar paquetes adicionales.

```bash
git clone --single-branch -b portafolio https://github.com/AndresBarriosProgramacion26/SOFTWARE_FJ.git portafolio
cd portafolio
python3 reparto/reparto.py 60000 15000 0
python3 turnos/turnos.py 09:00-11:00 10:00-12:00
python3 -m unittest -v
```

En Windows puedes sustituir `python3` por `py -3.11`.

### Retos de programación

[Recursividad en Python](./contribuciones/AndresBarriosProgramacion26.py) · Mi propuesta para el [reto #06 de MoureDev](https://github.com/mouredev/roadmap-retos-programacion/tree/main/Roadmap/06%20-%20RECURSIVIDAD) incluye una cuenta atrás, factorial y Fibonacci con caché.
