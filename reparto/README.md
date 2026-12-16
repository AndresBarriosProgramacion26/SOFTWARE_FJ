# Reparto

Cada argumento indica cuánto adelantó una persona en pesos enteros. Incluye un cero por cada persona que no haya pagado.

```console
$ python3 reparto.py 60000 15000 0
Persona 2 → Persona 1 · $ 10,000
Persona 3 → Persona 1 · $ 25,000
```

El total es de 75 000 pesos. Cada persona termina pagando 25 000. Si la división deja un residuo, las primeras personas de la lista asumen un peso adicional cada una hasta cubrirlo.
