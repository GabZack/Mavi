import os
import webbrowser

appdata = os.getenv("APPDATA")
caminho_todo_appdata = os.path.join(appdata ,"Microsoft","Windows","Start Menu","Programs")
programdata = os.getenv("PROGRAMDATA")
caminho_todo_programdata =os.path.join(programdata ,"Microsoft","Windows","Start Menu","Programs")
datas = [caminho_todo_programdata , caminho_todo_appdata]
def abrir(acesso):
    abriu = False
    acesso = acesso.lower()
    for data in datas:
        for item in os.listdir(data):
            if os.path.isdir(os.path.join(data, item)):
                pasta =os.listdir(os.path.join(data, item))
                for arquivo in pasta:
                    if acesso in arquivo.lower():
                        os.startfile(os.path.join(data,item, arquivo))
                        abriu = True
            else:
                if acesso in item.lower():
                    os.startfile(os.path.join(data, item))
                    abriu = True
    if abriu == False:
        acesso = acesso.replace(" ","+")
        webbrowser.open(
            "https://duckduckgo.com/?q=!"
            +acesso
        )




if __name__ == "__main__":
    abrir(acesso="mercado livre")