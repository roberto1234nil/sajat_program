import random
import time
import json
import os


class Karakter:
    def __init__(self, nev, kaszt, hp, max_hp, tamadas, mana, inventory, szint, xp):
        self.nev = nev  # Ez lesz a mentés fájlneve is
        self.kaszt = kaszt
        self.hp = hp
        self.max_hp = max_hp
        self.tamadas = tamadas
        self.mana = mana
        self.inventory = inventory
        self.szint = szint
        self.xp = xp

    def __str__(self):
        return f"[{self.kaszt}] Szint: {self.szint} | HP: {self.hp}/{self.max_hp} | ATK: {self.tamadas}"

    def mentes(self):
        adatok = {
            "nev": self.nev,
            "kaszt": self.kaszt,
            "hp": self.hp,
            "max_hp": self.max_hp,
            "tamadas": self.tamadas,
            "mana": self.mana,
            "inventory": self.inventory,
            "szint": self.szint,
            "xp": self.xp
        }
        fajlnev = f"{self.nev}.json"
        with open(fajlnev, "w", encoding="utf-8") as f:
            json.dump(adatok, f, ensure_ascii=False, indent=4)
        print(f"\n>>> Játék elmentve mint: {fajlnev} <<<")

    def szint_lepes_ellenorzes(self):
        szukseges_xp = self.szint * 100
        if self.xp >= szukseges_xp:
            self.szint += 1
            self.xp -= szukseges_xp
            self.max_hp += 20
            self.hp = self.max_hp
            self.tamadas += 5
            print(f"\n✨ SZINTLÉPÉS! Mostantól {self.szint}. szintű vagy!")


# --- Mentéskezelő funkciók ---

def betoltes_menü():
    mentesek = [f for f in os.listdir() if f.endswith('.json')]

    if not mentesek:
        print("\nNincs korábbi mentés.")
        return None

    print("\n=== ELÉRHETŐ MENTÉSEK ===")
    for i, mentes in enumerate(mentesek):
        print(f"{i + 1}. {mentes}")
    print("0. Új játék indítása")

    valasztas = input("\nVálassz egy számot: ")
    if valasztas == "0" or not valasztas.isdigit():
        return None

    index = int(valasztas) - 1
    if 0 <= index < len(mentesek):
        with open(mentesek[index], "r", encoding="utf-8") as f:
            d = json.load(f)
            return Karakter(d["nev"], d["kaszt"], d["hp"], d["max_hp"],
                            d["tamadas"], d["mana"], d["inventory"], d["szint"], d["xp"])
    return None


def uj_karakter_letrehozas():
    print("\n=== ÚJ KARAKTER LÉTREHOZÁSA ===")
    nev = input("Add meg a karaktered nevét (ez lesz a mentés neve is): ").strip()
    if not nev: nev = "Hero"

    hosok = [
        {"kaszt": "Harcos", "hp": 150, "atk": 20, "mana": 10},
        {"kaszt": "Mágus", "hp": 80, "atk": 30, "mana": 60},
        {"kaszt": "Íjász", "hp": 110, "atk": 25, "mana": 25}
    ]

    print("\nVálassz kasztot:")
    for i, h in enumerate(hosok):
        print(f"{i + 1}. {h['kaszt']} (HP: {h['hp']}, ATK: {h['atk']})")

    v = input("Választás: ")
    k = hosok[int(v) - 1] if v.isdigit() and 0 < int(v) <= len(hosok) else hosok[0]

    return Karakter(nev, k['kaszt'], k['hp'], k['hp'], k['atk'], k['mana'], ["Gyógyital"], 1, 0)


# --- Harcrendszer ---

def harc(jatekos, szint):
    szornyek = ["Goblin", "Farkas", "Ork", "Gonosz Programozó"]
    e_nev = random.choice(szornyek)
    e_hp = 30 + (szint * 15)
    e_atk = 5 + (szint * 5)

    print(f"\n--- ELLENSÉG: {e_nev} (Szint: {szint}) ---")

    while jatekos.hp > 0 and e_hp > 0:
        print(f"\n{jatekos.nev} ({jatekos.hp} HP) vs {e_nev} ({e_hp} HP)")
        valasz = input("1. Támadás | 2. Gyógyítás | 3. Mentés és Kilépés: ")

        if valasz == "3":
            jatekos.mentes()
            return "quit"

        if valasz == "1":
            seb = random.randint(jatekos.tamadas - 5, jatekos.tamadas + 5)
            e_hp -= seb
            print(f"> Okoztál {seb} sebzést!")
        elif valasz == "2":
            if "Gyógyital" in jatekos.inventory:
                jatekos.hp = min(jatekos.max_hp, jatekos.hp + 40)
                jatekos.inventory.remove("Gyógyital")
                print("> HP feltöltve! (+40)")
            else:
                print("> Nincs gyógyitalod!")

        if e_hp > 0:
            s_seb = random.randint(e_atk - 2, e_atk + 2)
            jatekos.hp -= s_seb
            print(f"> {e_nev} visszacsapott: {s_seb} sebzés!")

    if jatekos.hp <= 0: return "halal"

    jatekos.xp += 50 + (szint * 10)
    jatekos.szint_lepes_ellenorzes()
    if random.random() < 0.3: jatekos.inventory.append("Gyógyital")
    return "tovabb"


# --- Főprogram ---

def main():
    print("=== ÜDVÖZÖLLEK A KALANDBAN! ===")
    jatekos = betoltes_menü()

    if not jatekos:
        jatekos = uj_karakter_letrehozas()

    kor = jatekos.szint
    while jatekos.hp > 0:
        eredmeny = harc(jatekos, kor)

        if eredmeny == "quit":
            break
        elif eredmeny == "halal":
            print(f"\n{jatekos.nev} elesett a harcban. A mentés törlődik.")
            if os.path.exists(f"{jatekos.nev}.json"):
                os.remove(f"{jatekos.nev}.json")
            break
        else:
            kor += 1
            print("\nKövetkező kör...")
            time.sleep(1)


if __name__ == "__main__":
    main()