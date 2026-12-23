import speech_recognition as sr
import Falar


def ouvir_microfone(liberar):
    recognizer = sr.Recognizer()
    while True:
        try:
            with sr.Microphone() as source:
                print("Pode falar:")
                recognizer.adjust_for_ambient_noise(source)
                fala = recognizer.listen(source)

            try:
                frase = recognizer.recognize_google(fala, language="pt-BR")
                frase = frase.lower()
                print(frase)
                return frase
            except sr.UnknownValueError:
                if liberar:
                    Falar.falar(texto="Não entendi o que você falou, por favor repita!")
        except sr.RequestError:
            if liberar:
                Falar.falar(texto="Ops, houve um problema no Google, por favor, tente novamente mais tarde")
            return ""


if __name__ == "__main__":
    ouvir_microfone(liberar=True)
