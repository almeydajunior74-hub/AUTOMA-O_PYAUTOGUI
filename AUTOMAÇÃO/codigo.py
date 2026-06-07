# criando automação para cadastrar produtos 


import pyautogui as pa
from time import sleep 
import pandas

#dados
tabela = pandas.read_csv("produtos.csv")
link=("https://dlp.hashtagtreinamentos.com/python/intensivao/login")


pa.PAUSE = 0.8
pa.press("win") 
pa.write("chorme")
pa.press("enter")
pa.write(link)
pa.press("enter")
sleep(1)
pa.click(x=-1240, y=406)
pa.write("junior.estudos2026@gmail.com")
pa.press("tab")
pa.write("estudos2026")
pa.press("tab")
pa.press("enter")
sleep(1)
print(tabela)

for linha in tabela.index:
    pa.click(x=-1237, y=290)

    codigo = str(tabela.loc[linha,"codigo"])
    pa.write(codigo)
    pa.press("tab")

    marca = tabela.loc[linha,"marca"]
    pa.write(marca)
    pa.press("tab")

    tipo = tabela.loc[linha,"tipo"] 
    pa.write(tipo)
    pa.press("tab")

    categoria = str(tabela.loc[linha,"categoria"])
    pa.write(categoria)
    pa.press("tab")

    preco = str(tabela.loc[linha,"preco_unitario"])
    pa.write(preco)
    pa.press("tab")

    custo = str(tabela.loc[linha,"custo"])
    pa.write(custo)
    pa.press("tab")

    obs = str(tabela.loc[linha,"obs"])
    if obs!= "nan":
        pa.write(obs)

    pa.press("tab")

    
    pa.press("enter")
    pa.scroll(50)
    sleep(1)