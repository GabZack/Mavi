import Ouvir
import Falar
import Perguntar

if __name__ == "__main__":
    while True:
        text = Ouvir.ouvir_microfone()
        Falar.falar(texto=Perguntar.perguntar(text))
        if "desligar" in text:
            text = ""
            break
