print("Yipeeeeeeeeeeeeeeeeeee!")

"""import random

endpont = 0
szgpont = 0
for i in range(5):
    entipp = input("Kő, papír vagy óllo").lower()
    szgtipp = random.choice(("Kő","Papír","óllo"))
    if entipp == szgtipp:
        print(f"Mindkettő tippje az {entipp}")
    elif entipp == "kő" and szgtipp == "óllo" or\
        entipp == "óllo" and szgtipp == "papír" or\
        entipp == "papír" and szgtipp == "kő":
        print("Megnyerted a kört")
        endpont += 1
    else:
        print("Elveszítetted a kört")
        szgpont += 1"""







"""szoveg = input("Írj be egy mondatot: ").lower()
ujszoveg = ""
for karakter in szoveg:
    if karakter == "a": ujszoveg += "4"
    elif karakter == "e": ujszoveg += "3"
    elif karakter == "i" or karakter == "í": ujszoveg += "1"
    elif karakter == "o": ujszoveg += "0"
    else: 
        ujszoveg += karakter
print(ujszoveg.capitalize())"""





"""prim = True
szam = int(input("Adj meg egy egész számot: "))
if szam < 0:
    print("A szám negatív, nem prím")
elif szam == 0:
    print("A szám nulla, nem prím")
elif szam == 1:
    print("A szám egy, nem prím")
elif szam == 2:
    print("A szám kettő, nem prím")
else:
    for oszto in range(2, szam // 2 + 1):
        if szam % oszto == 0:
            prim = False
            break

if prim:
    print(f"A {szam} prím")
else:
    print(f"A {szam} nem prím")"""



"""import random
szamlalo = 0
for perc in range(1, 13):
    pulzus = random.randint(110, 190)
    if pulzus < 140:
        zona = "Bemelegítő zóna"
    elif 140 <= pulzus <= 165:
        zona = "Zsírégető zóna"
    else:
        zona = "Anaerob zóna"
    print(f"{perc}. Perc: {pulzus} bpm - {zona}")
print(f"Wiuuu Wiuuu Wiuuu zónába léptél {szamlalo} alkalommal")





lista = [[0]*20]*20"""









import random
dragon_hp = 300
for i in range(5):
    alapsebzes = random.randint(20,100)
    critical = random.randint(1,5)
    if critical == 5:
        alapsebzes*2
    elif critical == 1:
        alapsebzes = 0
    else:
        alapsebzes = alapsebzes
    dragon_hp -= alapsebzes
    print(f"{i + 1}. kör és {dragon_hp}")
    if dragon_hp < 0:
        print("Legyőzted Yipeeeee!!!")
        break
    else:
        print(f"Még {dragon_hp} van hátra")
