import os

appdata = os.getenv("APPDATA")
caminho_todo_appdata = os.path.join(appdata ,"Microsoft","Windows","Start Menu","Programs")
itens_appdata = os.listdir(caminho_todo_appdata)
def abrir(acesso):
    acesso = acesso.lower()
    for item in itens_appdata:
        if os.path.isdir(os.path.join(caminho_todo_appdata, item)):
            pasta =os.listdir(os.path.join(caminho_todo_appdata, item))
            for arquivo in pasta:
                if acesso in arquivo.lower():
                    os.startfile(os.path.join(caminho_todo_appdata,item, arquivo))
        else:
            if acesso in item.lower():
                os.startfile(os.path.join(caminho_todo_appdata, item))


if __name__ == "__main__":
    abrir(acesso="Opera")


