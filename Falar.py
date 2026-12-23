import pyttsx3
import winsound


def falar(texto):
    local = ""
    init = pyttsx3.init()
    for i in init.getProperty("voices"):
        if "Portuguese" in i.name or "Brazil" in i.name or "Brasil" in i.name:
            local = i.id
    if local == "":
        print("Não foi possível achar uma voz em português, para rodar a Mavi, "
        "por favor, baixe uma")
    else:
        init.setProperty("voice", local)
        init.say(texto)
        init.runAndWait()


def som():
    winsound.PlaySound("sons/bip.wav", winsound.SND_FILENAME)


if __name__ == "__main__":
    falar(texto="Olá, eu sou a Mavi, sua assistente virtual")
    som()