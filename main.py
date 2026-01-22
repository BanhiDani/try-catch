
def index():
    lista = [10,20,30]

    try:
        index = int(input("Add meg az indexet! "))
        elem = lista[index]
    except ValueError:
        print("Nem számot adtál meg")

    except IndexError:
        print("Ez az index nem létezik")

    else:
        print(elem)

def fajl_hiba():
    try:
        with open("szoveg.txt", "r", encoding="utf-8") as f:
            szoveg = f.readlines()
    except FileNotFoundError:
        print("A fájl nem létezik")
    else:
        print(szoveg)
    
def nevek():
    megfelelo = False
    try:
        with open("nevek.txt", "r", encoding="UTF-8") as f:
            osszes_nev = f.readlines()
    except FileNotFoundError:
        print("Nincs ilyen fájl")
    while not megfelelo:
        try:
            index = int(input("Add meg az indexet! "))
            nev = osszes_nev[index].strip()
            if index < 0:
                raise IndexError
        except ValueError:
            print("Ez nem egy szám")
        except IndexError:
            print("Ez nem egy létező index")
        else:
            megfelelo = True
            print(nev)


nevek()