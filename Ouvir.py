import speech_recognition as sr
import Falar
def ouvir_microfone(liberar):
    recognizer = sr.Recognizer()
    while True:
            try:
                with sr.Microphone() as source:
                    recognizer.adjust_for_ambient_noise(source)
                    fala = recognizer.listen(source)

                try:
                    frase = recognizer.recognize_google(fala, language="pt-BR")
                    frase = frase.lower()
                    print(frase)
                    return frase
                except sr.UnknownValueError:
                    if liberar  == True:
                        Falar.falar(texto="Não entendi o que você falou, por favor repita!")
            except sr.RequestError:
                if liberar  == True:
                    Falar.falar(texto="Ops, Houve um problema no google, Por favor, tente novamente mais tarde")
                return ""


if __name__ == "__main__":
    ouvir_microfone(liberar=True)
