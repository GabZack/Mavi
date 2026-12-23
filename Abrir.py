import os
import webbrowser

appdata = os.getenv("APPDATA")
caminho_todo_appdata = os.path.join(appdata, "Microsoft", "Windows", "Start Menu", "Programs")
programdata = os.getenv("PROGRAMDATA")
caminho_todo_programdata = os.path.join(programdata, "Microsoft", "Windows", "Start Menu", "Programs")
datas = [caminho_todo_programdata, caminho_todo_appdata]


def abrir(acesso):
    if acesso == "":
        return
    programas_nomes = []
    programas_caminho = []
    abriu = False
    acesso = acesso.lower()
    for data in datas:
        for item in os.listdir(data):
            if os.path.isdir(os.path.join(data, item)):
                pasta = os.listdir(os.path.join(data, item))
                for arquivo in pasta:
                    if not arquivo.lower().endswith(".lnk"):
                        continue
                    if acesso in arquivo.lower():
                        programas_nomes.append(arquivo.lower())
                        caminho_pasta = os.path.join(data, item, arquivo)
                        programas_caminho.append(caminho_pasta)
                        abriu = True
            else:
                if not item.lower().endswith(".lnk"):
                    continue
                if acesso in item.lower():
                    programas_nomes.append(item.lower())
                    caminho_nao_pasta = os.path.join(data, item)
                    programas_caminho.append(caminho_nao_pasta)
                    abriu = True
    if abriu:
        menor = min(programas_nomes, key=len)
        posicao_menor = programas_nomes.index(menor)
        os.startfile(programas_caminho[posicao_menor])
    else:
        acesso = acesso.replace(" ", "+")
        webbrowser.open(
            "https://duckduckgo.com/?q=! "
            +acesso
        )


if __name__ == "__main__":
    abrir(acesso="Visual")