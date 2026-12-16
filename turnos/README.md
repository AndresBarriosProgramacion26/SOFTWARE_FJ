# Turnos

Consulta huecos de al menos 30 minutos entre las 08:00 y las 18:00. Introduce las citas de un mismo día en formato de 24 horas. El orden es indiferente.

```console
$ python3 turnos.py 09:00-11:00 10:00-12:00
08:00 – 09:00 · 60 min
12:00 – 18:00 · 360 min
```

Añade `--minimo 90` para buscar espacios de al menos una hora y media. En el ejemplo solo quedaría disponible la tarde.
