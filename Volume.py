import ctypes


def volume(passo, nivel=None):
    if nivel is None:
        rep = 5
    else:
        rep = nivel * 5
    if passo == "aumentar":
        tecla = 0xAF
    elif passo == "diminuir":
        tecla = 0xAE
    elif passo == "exato":
        if nivel is not None:
            for i in range(50):
                ctypes.windll.user32.keybd_event(0xAE, 0, 0, 0)
                ctypes.windll.user32.keybd_event(0xAE, 0, 2, 0)
            tecla = 0xAF
        else:
            return

    for i in range(rep):
        ctypes.windll.user32.keybd_event(tecla, 0, 0, 0)
        ctypes.windll.user32.keybd_event(tecla, 0, 2, 0)


if __name__ == "__main__":
    volume(passo="exato", nivel=3)
    