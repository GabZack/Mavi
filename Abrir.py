import os

appdata = os.getenv("APPDATA")
caminho_todo = os.path.join(appdata ,"Microsoft","Windows","Start Menu","Programs")
itens = os.listdir(caminho_todo)
def abrir(acesso):
    acesso = acesso.lower()
    for item in itens:
        if acesso in item.lower():
            os.startfile(os.path.join(caminho_todo, item))


if __name__ == "__main__":
    abrir(acesso="code")


