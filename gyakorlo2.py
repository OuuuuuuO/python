"""import random
x = 0
y = 0
for i in range(20):
    iranyok = ("észak","dél","kelet","nyugat")
    irany = random.choice(iranyok)
    if irany == "észak":
        y += 1
    elif irany == "dél":
        y -= 1
    elif irany == "kelet":
        x += 1
    else:
        x -= 1
print(f"{x} {y}")
print(f"Távolság: {abs(x) + abs(y)}")
"""


import random
osszeg = 0
for nap in range (1,11):
    talalt_penz = random.randint(100,500)
    osszeg += talalt_penz
    print(f"{nap}. nap. Találtam {osszeg} Ft-ot. Összesen {osszeg} Ft")
    if osszeg > 2500:
        print("Vehetek egy pizzát.")
        osszeg -= 2500

szokoz = 10
for szorzo in range (1,11):
    print(" "*szokoz, end="")
    print("*"*szorzo*2)
    szokoz -= 1
print('       "\O_o/" ')




a=0; e=0; i=0; o=0; u=0
mondat = "Merry Christmas and Happy New Year"
for betu in mondat.lower():
    if betu == "a": a+=1
    elif betu == "e": e+=1
    elif betu == "i": i+=1
    elif betu == "o": o+=1
    elif betu == "u": u+=1
print(a,e,i,o,u)
print(' ._. ')





nojogsi = 0
for auto in range(1,16):
    auto = random.randint(30,100)
    if auto <50:
        print(f"{auto} Pontos")
    elif auto <65:
        print(f"{auto} Gyorshajtás - Csekk: 20.000Ft")
    else:
        print(f"{auto} Durva szabályszegés - Jogosítvány elvétele!")
        nojogsi += 1
print(f"{nojogsi} Embernek vették el a jogosítványát.")




"""talalt = False
for i in range(3):
    pin_kod = int(input("Add meg a PIN-kódod: "))
    if pin_kod == 1234:
        print("Belépés engedélyezve")
        talalt = True
        break
if talalt == False:
    print("Kártya Zárolva")"""






gyartosor = list()
for i in range(20):
    csoki = random.randint(90,110)
    gyartosor.append(csoki)

for csoki_suly in gyartosor:
    if csoki_suly < 94 or csoki_suly > 106:
        print(f"{csoki_suly} SELEJT")
    else:
        print(f"{csoki_suly} OK")
        