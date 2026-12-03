import Ouvir
import Falar
import Perguntar

if __name__ == "__main__":
    while True:
        text = Ouvir.ouvir_microfone()
        if "desligar" in text:
            break
        
        Falar.falar(texto=Perguntar.perguntar(text))
