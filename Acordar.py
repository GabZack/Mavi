import Ouvir


def acordar():
    while True:
        bruto = Ouvir.ouvir_microfone(liberar=False)
        if bruto.startswith("mavi"):
            break

    return bruto


if __name__ == "__main__":
    acordar()