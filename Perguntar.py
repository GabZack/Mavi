import Ouvir
from dotenv import load_dotenv
from groq import Groq
import Abrir
import json

load_dotenv()
cliente = Groq()
with open("prompt.txt", "r", encoding="utf-8") as arquivo:
    regras = arquivo.read()

def limpar(limpeza):
    limpeza = limpeza.replace("*","")
    return limpeza


def perguntar(frase):
    if frase != "":
        resposta = cliente.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[{"role": "system", "content": regras},
                    {"role": "user", "content": frase}
                        ],
            tools=[ 
                    {   
                        "type": "browser_search"
                    },
                    {
                        "type": "function",
                        "function": {
                            "name": "Abrir",
                            "description": "Use this tool "
                            "when it's necessary to open a website"
                            " or an app on the computer",
                            "parameters": {
                                "type": "object",
                                "properties":{
                                    "acesso":{
                                    "description": "acesso is the name of the website or app "
                                    "that is going to be opened",
                                    "type": "string"
                                    }
                                },
                                "required":
                                    ["acesso"]                    }
                        }
                    }
                ]
            )
        if resposta.choices[0].message.tool_calls != None:
            if resposta.choices[0].message.tool_calls[0].function.name == "Abrir":
                dicionario = json.loads( resposta.choices[0].message.tool_calls[0].function.arguments)
                Abrir.abrir(acesso=dicionario["acesso"])
                return "Abrindo "+ dicionario["acesso"]
        return limpar(resposta.choices[0].message.content)
    else:
        return "Houve um problema de conexão, por favor, espere e tente novamente mais tarde!"



if __name__ == "__main__":
    print(perguntar(Ouvir.ouvir_microfone(liberar= True)))