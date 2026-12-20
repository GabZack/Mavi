import ctypes

def volume(passo):
    for i in range(5):
        if passo == "aumentar":
            ctypes.windll.user32.keybd_event(0xAF,0,0,0)
            ctypes.windll.user32.keybd_event(0xAF,0,2,0)
        elif passo == "diminuir":
            ctypes.windll.user32.keybd_event(0xAE,0,0,0)
            ctypes.windll.user32.keybd_event(0xAE,0,2,0)


if __name__ == "__main__":
    volume(passo= "aumentar")
    