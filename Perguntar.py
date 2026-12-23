import Ouvir
from dotenv import load_dotenv
from groq import Groq, RateLimitError, APIConnectionError, APIError
import Abrir
import Volume
import json
import os


load_dotenv()
cliente = Groq()
pasta = os.path.dirname(__file__)
pasta_entrada = os.path.join(pasta, "prompt.txt")
with open(pasta_entrada, "r", encoding="utf-8") as arquivo:
    regras = arquivo.read()


def limpar(limpeza):
    limpeza = limpeza.replace("*", "")
    return limpeza


def perguntar(frase):
    try:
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
                                    "properties": {
                                        "acesso": {
                                            "description": "acesso is the name of the website or app "
                                            "that is going to be opened",
                                            "type": "string"
                                        }
                                    },
                                    "required":
                                    ["acesso"]
                                }
                            }
                        },
                        {
                            "type": "function",
                            "function": {
                                "name": "Volume",
                                "description": "Use this tool when "
                                "it's necessary to change the volume",
                                "parameters": {
                                    "type": "object",
                                    "properties": {
                                        "passo": {
                                            "description": "passo means if the user wants to "
                                            "increase or decrease the volume, or it can be exato, "
                                            "which means an exact number",
                                            "enum": ["aumentar", "diminuir", "exato"],
                                            "type": "string"
                                        },
                                        "nivel": {
                                            "description": "nivel is an exact mark in the volume, "
                                            "that can be from 0 to 10, or how many levels to increase or decrease",
                                            "type": "integer"
                                        },
                                    },
                                    "required":
                                        ["passo"]
                                }
                            }
                        }
                    ]
                )
            if resposta.choices[0].message.tool_calls is not None:
                if resposta.choices[0].message.tool_calls[0].function.name == "Abrir":
                    dicionario_abrir = json.loads(resposta.choices[0].message.tool_calls[0].function.arguments)
                    Abrir.abrir(acesso=dicionario_abrir["acesso"])
                    return "Abrindo " + dicionario_abrir["acesso"]
                dicionario_volume = json.loads(resposta.choices[0].message.tool_calls[0].function.arguments)
                Volume.volume(passo=dicionario_volume["passo"], nivel=dicionario_volume.get("nivel"))
                return "Ajustando volume"
            return limpar(resposta.choices[0].message.content)
        else:
            return ""
    except RateLimitError:
        return "Acabaram seus tokens do dia"
    except APIConnectionError:
        return "Não foi possível conectar-se com o Groq"
    except APIError:
        return "Houve um erro, por favor, tente novamente mais tarde"


if __name__ == "__main__":
    print(perguntar(Ouvir.ouvir_microfone(liberar=True)))