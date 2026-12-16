"""Divide una cuenta en pesos enteros sin perder el residuo."""
import argparse


def repartir(pagos):
    if not pagos or any(type(p) is not int or p < 0 for p in pagos):
        raise ValueError("Indica uno o más pagos en pesos enteros no negativos.")
    cuota, extra = divmod(sum(pagos), len(pagos))
    saldos = [p - cuota - int(i < extra) for i, p in enumerate(pagos)]
    cobros = iter(i for i, saldo in enumerate(saldos) if saldo > 0)
    destino = next(cobros, None)
    movimientos = []
    for origen, saldo in enumerate(saldos):
        while saldo < 0:
            monto = min(-saldo, saldos[destino])
            movimientos.append((origen + 1, destino + 1, monto))
            saldo += monto
            saldos[destino] -= monto
            if not saldos[destino]:
                destino = next(cobros, None)
    return movimientos


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pagos", nargs="+", type=int)
    try:
        movimientos = repartir(parser.parse_args().pagos)
    except ValueError as error:
        parser.error(str(error))
    for origen, destino, monto in movimientos:
        print(f"Persona {origen} → Persona {destino} · $ {monto:,}")
    if not movimientos:
        print("Cuentas saldadas")
