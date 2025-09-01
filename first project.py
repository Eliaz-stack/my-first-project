word = "banane"
try0 = ""
try1 = 0

print("bienvenue dans mon jeux ou il faut devenier le mot que j'ai choisi !")
while try0 != word and try1 < 10:
    try0 = input("Choisi un mot ! : ")
    if try0 == word:
        print("Felicitation !")
    else:
        try1 += 1
        print("Oh non ressaie ! tu as eu", try1, "tentative ! ")
        if try1 == 2:
            print("Indice : le mot est un fruit ")
if try0 != word:
    print("game over..")


