import random
import time


class Karakter:
    def __init__(self, nev, kaszt, hp, tamadas, mana):
        self.nev = nev
        self.kaszt = kaszt
        self.max_hp = hp
        self.hp = hp
        self.tamadas = tamadas
        self.mana = mana
        self.inventory = ["Gyógyital"]
        self.szint = 1
        self.xp = 0

    def __str__(self):
        return f"{self.kaszt} (HP: {self.hp}/{self.max_hp}, ATK: {self.tamadas}, Mana: {self.mana})"


# --- Karakter generálás ---
def karakter_letrehozas():
    hosok = [
        Karakter("Hős", "Harcos", hp=150, tamadas=18, mana=10),
        Karakter("Hős", "Mágus", hp=80, tamadas=28, mana=60),
        Karakter("Hős", "Íjász", hp=110, tamadas=22, mana=25)
    ]
    print("--- VÁLASSZ KARAKTERT (vagy írd be: 'quit' a kilépéshez) ---")
    for i, h in enumerate(hosok):
        print(f"{i + 1}. {h}")

    valasz = input("\nVálasztásod (szám): ").lower()
    if valasz == "quit":
        return None
    try:
        return hosok[int(valasz) - 1]
    except:
        print("Érvénytelen, alapértelmezett Harcos kiválasztva.")
        return hosok[0]


# --- Harc funkció ---
def harc(jatekos, szorny_szint):
    # Generálunk egy ellenséget, ami a játékos szintjéhez igazodik
    szornyek = ["Goblin", "Farkas", "Ork", "Csontváz"]
    nev = random.choice(szornyek)
    szorny_hp = 40 + (szorny_szint * 15)
    szorny_atk = 10 + (szorny_szint * 3)

    print(f"\n--- ÚJ ELLENSÉG: {nev} (Szint: {szorny_szint}) ---")

    while jatekos.hp > 0 and szorny_hp > 0:
        print(f"\n{jatekos.kaszt}: {jatekos.hp} HP | {nev}: {szorny_hp} HP")
        print("Parancsok: [1] Támadás | [2] Gyógyítás | [quit] Kilépés")

        cselekvés = input("Mit teszel? ").lower()

        if cselekvés == "quit":
            return "quit"

        if cselekvés == "1":
            seb = random.randint(jatekos.tamadas - 5, jatekos.tamadas + 5)
            szorny_hp -= seb
            print(f"> Megsebezted a(z) {nev}-t: {seb} sebzés!")
        elif cselekvés == "2":
            if "Gyógyital" in jatekos.inventory:
                jatekos.hp = min(jatekos.max_hp, jatekos.hp + 40)
                jatekos.inventory.remove("Gyógyital")
                print("> Megittál egy gyógyitalt! +40 HP")
            else:
                print("> Nincs több italod!")

        # Szörny köre
        if szorny_hp > 0:
            s_seb = random.randint(szorny_atk - 3, szorny_atk + 3)
            jatekos.hp -= s_seb
            print(f"> A(z) {nev} megütött: {s_seb} sebzés!")

    if jatekos.hp <= 0:
        return "halal"
    else:
        print(f"\nGratulálok! Legyőzted a(z) {nev}-t!")
        # Loot esély
        if random.random() < 0.4:
            jatekos.inventory.append("Gyógyital")
            print("--- Találtál egy gyógyitalt a test mellett! ---")
        return "gyozelem"


# --- FŐ CIKLUS ---
def jatek_inditasa():
    hos = karakter_letrehozas()
    if not hos: return

    szint_szamlalo = 1
    while hos.hp > 0:
        eredmeny = harc(hos, szint_szamlalo)

        if eredmeny == "quit":
            print(f"\nElfáradtál a kalandban. A(z) {szint_szamlalo}. szintig jutottál el.")
            break
        elif eredmeny == "halal":
            print("\nMeghaltál... A játéknak vége.")
            break
        else:
            szint_szamlalo += 1
            print(f"Készülj, jön a következő szint: {szint_szamlalo}")
            time.sleep(1)


jatek_inditasa()