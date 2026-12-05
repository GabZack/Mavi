import Ouvir
import Falar
import Perguntar
import Acordar

if __name__ == "__main__":
    while True:
        pedido_bruto = Acordar.acordar()
        if pedido_bruto == "mavi":
            Falar.som()
            text = Ouvir.ouvir_microfone()
            if "desligar" in text:
                break
            Falar.falar(texto=Perguntar.perguntar(text))
        elif "desligar" in pedido_bruto:
            break
        else:
            Falar.falar(texto=Perguntar.perguntar(pedido_bruto))

