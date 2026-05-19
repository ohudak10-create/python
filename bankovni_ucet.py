class Ucet:
    def __init__(self, majitel, zustatek):
        self.majitel = majitel
        self.zustatek = zustatek

    def Info(self):
        print(f"Majitel: {self.majitel}, Zůstatek: {self.zustatek} Kč")

    def Transakce(self, castka, typ):
        if typ == "vklad":
            self.zustatek += castka
            print(f"Vklad {castka} Kč proveden. Nový zůstatek: {self.zustatek} Kč")
        elif typ == "výběr":
            if castka > self.zustatek:
                print(f"Nedostatečný zůstatek. Požadováno: {castka} Kč, Dostupno: {self.zustatek} Kč")
            else:
                self.zustatek -= castka
                print(f"Výběr {castka} Kč proveden. Nový zůstatek: {self.zustatek} Kč")
        else:
            print(f"Neznámý typ transakce: {typ}")

    def Prevod(self, castka, mena):
        kurzy = {"eur": 24.4, "usd": 22.1, "gbp": 27.3}
        mena = mena.lower()
        if mena not in kurzy:
            print(f"Neznámá měna: {mena}")
            return
        castka_czk = castka * kurzy[mena]
        if castka_czk > self.zustatek:
            print(f"Nedostatečný zůstatek pro převod {castka} {mena.upper()} ({castka_czk:.2f} Kč). Dostupno: {self.zustatek} Kč")
        else:
            self.zustatek -= castka_czk
            print(f"Převod {castka} {mena.upper()} = {castka_czk:.2f} Kč proveden. Nový zůstatek: {self.zustatek:.2f} Kč")


# --- Demo ---
ucet1 = Ucet("Jan Novák", 10000)
ucet2 = Ucet("Eva Svobodová", 5000)

print("=== Účet 1 ===")
ucet1.Info()
ucet1.Transakce(2000, "vklad")
ucet1.Transakce(500, "výběr")
ucet1.Transakce(15000, "výběr")  # nedostatečný zůstatek
ucet1.Prevod(100, "eur")         # 100 EUR = 2440 Kč
ucet1.Info()

print("\n=== Účet 2 ===")
ucet2.Info()
ucet2.Transakce(1000, "výběr")
ucet2.Prevod(50, "usd")          # 50 USD = 1105 Kč
ucet2.Prevod(200, "gbp")         # 200 GBP = 5460 Kč (nedostatek)
ucet2.Info()
