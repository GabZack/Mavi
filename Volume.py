import ctypes

def volume(passo,nivel= None):
    if passo == "aumentar":
        tecla = 0xAF
        if nivel == None:
            rep = 5
        else:
            rep = nivel * 5
    elif passo == "diminuir":
        tecla = 0xAE
        if nivel == None:
            rep = 5
        else:
            rep = nivel * 5
    elif passo == "exato":
        for i in range (50):
            ctypes.windll.user32.keybd_event(0xAE,0,0,0)
            ctypes.windll.user32.keybd_event(0xAE,0,2,0)
        tecla = 0xAF
        rep = nivel* 5


    for i in range(rep):
        ctypes.windll.user32.keybd_event(tecla,0,0,0)
        ctypes.windll.user32.keybd_event(tecla,0,2,0)


if __name__ == "__main__":
    volume(passo= "diminuir", nivel=3)
    