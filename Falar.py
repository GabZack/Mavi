import pyttsx3

def falar(texto):
    local = ""
    init = pyttsx3.init()
    for i in init.getProperty("voices"):
        if "Portuguese" in i.name or "Brazil" in i.name or "Brasil" in i.name:
            local = i.id
    
    init.setProperty("voice", local) 
    init.say(texto)
    init.runAndWait()

if __name__ == "__main__":
    falar(texto="Olá, eu sou a Mavi, sua assistente virtual.")