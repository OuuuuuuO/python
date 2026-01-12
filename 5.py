import random

#Megoldás 1
szam=random.randint(1,6)
print(szam)

#Megoldás 2
szam2_lista=[1,2,3,4,5,6]
szam2=random.choice(szam2_lista)
print(szam2)

print(f"A első kocka értéke {szam}. A második kocka értéke {szam2}.")



if (szam + szam2) % 2 == 0:
    print("Páros")
else:
    print("Nuh uh, nem páros")



tipp = input("Fej vagy írás? ").lower()
oldalak = ["fej","írás"]
erme = random.choice(oldalak)
if tipp == erme:
    print("Nyertél")
else:
    print("Hehehehaw nem nyertél!")



jegy = random.randint(1,5)
szoveges = ["elégtelen","elégséges","közepes","jó","jeles"]
print(f"Az osztályzatod {jegy} ({szoveges[jegy-1]})")



mese_szam = random.randint(1,10)
if mese_szam in [3,7,9]:
    print(f"Meseszám yipeee")
else:
    print(f"Nem mese szám :c")



allatok = ["kutya","macska","ló","tehén"]
valasztas = random.choice(allatok)
if valasztas == "kutya" or "macska":
    print(f"{valasztas} háziállat")



szaz=random.randint(1,100)
if szaz % 5 == 0:
    print("Osztható 5-el")
elif szaz % 3 == 0:
    print("Osztható 3-al")
elif szaz % 3 == 0 and szaz % 5 == 0:
    print=("Osztható 15-el")
else:
    print("Nem osztható 3-al és 5-el se")

ho = random.randint(-10,35)
if 0 > ho:
    print("fagyos")
elif 0 < ho < 15:
    print("hüvös")
elif 16 < ho < 25:
    print("kellemes")
else:
    print("meleg")