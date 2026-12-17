import os

appdata = os.getenv("APPDATA")
caminho_todo_appdata = os.path.join(appdata ,"Microsoft","Windows","Start Menu","Programs")
itens_appdata = os.listdir(caminho_todo_appdata)
programdata = os.getenv("PROGRAMDATA")
caminho_todo_programdata =os.path.join(programdata ,"Microsoft","Windows","Start Menu","Programs")
itens_programdata = os.listdir(caminho_todo_programdata)
datas = [caminho_todo_programdata , caminho_todo_appdata]
def abrir(acesso):
    acesso = acesso.lower()
    for data in datas:
        for item in os.listdir(data):
            if os.path.isdir(os.path.join(data, item)):
                pasta =os.listdir(os.path.join(data, item))
                for arquivo in pasta:
                    if acesso in arquivo.lower():
                        os.startfile(os.path.join(data,item, arquivo))
            else:
                if acesso in item.lower():
                    os.startfile(os.path.join(data, item))


if __name__ == "__main__":
    abrir(acesso="Visual")