import pyttsx3


def falar(texto):
    init = pyttsx3.init()
    init.setProperty("voice", r"HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_PT-BR_MARIA_11.0")
    init.say(texto)
    init.runAndWait()


if __name__ == "__main__":
    falar(texto="Olá, eu sou a Mavi, sua assistente virtual.")