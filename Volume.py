import ctypes

def volume(passo):
    if passo == "aumentar":
        tecla = 0xAF
    elif passo == "diminuir":
        tecla = 0xAE
    for i in range(5):
        ctypes.windll.user32.keybd_event(tecla,0,0,0)
        ctypes.windll.user32.keybd_event(tecla,0,2,0)


if __name__ == "__main__":
    volume(passo= "x")
    