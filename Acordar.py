import Ouvir

def acordar():
    while True:
        bruto = Ouvir.ouvir_microfone()
        if bruto.startswith("mavi"):
            break
if __name__ == "__main__":
    acordar()