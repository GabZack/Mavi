import Ouvir
import Falar
import Perguntar
import Acordar

if __name__ == "__main__":
    while True:
        Acordar.acordar()
        Falar.som()
        text = Ouvir.ouvir_microfone()
        if "desligar" in text:
            break
        
        Falar.falar(texto=Perguntar.perguntar(text))
