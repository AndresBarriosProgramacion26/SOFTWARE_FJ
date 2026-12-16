"""Encuentra espacios libres entre las 08:00 y las 18:00."""
import argparse
from datetime import datetime


def minutos(hora):
    valor = datetime.strptime(hora, "%H:%M")
    return valor.hour * 60 + valor.minute


def reloj(valor):
    return f"{valor // 60:02}:{valor % 60:02}"


def libres(ocupados, minimo=30):
    if minimo <= 0:
        raise ValueError("La duración debe ser positiva.")
    inicio, cierre = 480, 1080
    huecos = []
    for desde, hasta in sorted(ocupados):
        if not 0 <= desde < hasta <= 1440:
            raise ValueError("Intervalo inválido.")
        if min(desde, cierre) - inicio >= minimo:
            huecos.append((inicio, min(desde, cierre)))
        inicio = max(inicio, hasta)
    if cierre - inicio >= minimo:
        huecos.append((inicio, cierre))
    return huecos


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("citas", nargs="*", metavar="HH:MM-HH:MM")
    parser.add_argument("--minimo", type=int, default=30)
    args = parser.parse_args()
    try:
        citas = [tuple(map(minutos, cita.split("-"))) for cita in args.citas]
        horarios = libres(citas, args.minimo)
    except ValueError:
        parser.error("Usa intervalos como 09:00-10:30 y una duración positiva.")
    for inicio, fin in horarios:
        print(f"{reloj(inicio)} – {reloj(fin)} · {fin - inicio} min")
    if not horarios:
        print("Sin disponibilidad")
