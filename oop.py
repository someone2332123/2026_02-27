import osztaly

def beolvasas():
    diakok = []
    f = open("tizedikesek.txt", "r", encoding="utf8")
    # első sor eldobása
    f.readline()
    # maradék sor listába kerülnek 
    sorok = f.readlines()
    f.close
    for i in range(len(sorok)):
        darabok = sorok[i].split("/")
        diak = osztaly.Diak(darabok[0], darabok[1], darabok[2])
        diakok.append(diak)
    return diakok