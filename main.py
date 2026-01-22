"""Kivétel kezelés

try - catch - finally
try - except - finally
"""

"""hiba=True
while hiba:
    try:
        szam=int(input("Kérek egy számot: "))
    except ValueError:
        print("Nem számot adtál meg!")
    else:
        hiba=False
print(szam)"""

"""
Kérjünk be két számot, ás osszuk el, írjuk ki a hányadosukat
"""
"""try:
    szam1=int(input("Kérek egy számot: "))
    szam2=int(input("Kérek egy számot: "))
    osztas=szam1/szam2
except ZeroDivisionError:
    print("Nem lehet nulla!")
except ValueError:
    print("Nem számot adtál meg!")
except:
    print("Valamilyen hiba történt!")
else:
    print(osztas)"""

"""
Lista indexelése
IndexError
"""
"""lista=[1, 55, 24]

try:
    i=int(input("Kérek egy indexet: "))
    elem=lista[i]
except IndexError:
    print("Nincs ilyen index!")
except ValueError:
    print("Nem megfelelő a szám!")
except:
    print("Valamilyen hiba történt!")
else:
    print(elem)"""

"""
olvasd be a szoveg.txt fájl tartalmát
filenotfound error
"""

"""try:
    f=open("szoveg.txt","r",encoding="UTF-8")
    tartalom=f.readlines()
    f.close()
except FileNotFoundError:
    print("A fájl nem található!")
print(tartalom)"""

"""
készíts egy fájlban egy nevekből álló listát, olvasd be a fájlt, kérj be egy indexet és írdki hozzá a nevet
"""

try:
    f=open("nevek.txt","r",encoding="UTF-8")
    nevek=f.readlines()
    f.close()
    rossz=True
    while rossz:
        try:
            i=int(input("kérek egy indexet: "))
            print(nevek[i])
            rossz=False
        except ValueError:
            print("Nem megfelelő számot adtál meg!")
        except IndexError:
            print("Nincs ilyen index!")

except FileNotFoundError:
    print("A fájl nem található!")