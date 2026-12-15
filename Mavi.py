import Ouvir
import Falar
import Perguntar
import Acordar

if __name__ == "__main__":
    while True:
        pedido_bruto = Acordar.acordar()
        if pedido_bruto.startswith("mavi"):
            Falar.som()
            if pedido_bruto == "mavi":
                pedido_bruto = Ouvir.ouvir_microfone(liberar=True)
        if pedido_bruto == "mavi desligar" or pedido_bruto == "desligar":
            break
        Falar.falar(texto=Perguntar.perguntar(pedido_bruto))

 