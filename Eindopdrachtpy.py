import random
import os

kleuren = ["Schoppen ♠", "Harten ♥", "Ruiten ♦", "Klaver ♣"]
namen = ["Aas", "Heer", "Dame", "Boer"] + [str(n) for n in range(10, 1, -1)]

def maak_deck():
    deck = []
    for kleur in kleuren:
        for naam in namen:
            waarde = 11 if naam == "Aas" else 10 if naam in ["Heer", "Dame", "Boer"] else int(naam)
            deck.append({"kleur": kleur, "naam": naam, "waarde": waarde})
    random.shuffle(deck)
    return deck

def toon_hand(hand):
    return " | ".join([f"[{kaart['kleur']} {kaart['naam']}]" for kaart in hand])

def bereken_score(hand):
    score = sum(kaart["waarde"] for kaart in hand)
    azen = [kaart for kaart in hand if kaart["naam"] == "Aas"]
    while score > 21 and azen:
        score -= 10
        azen.pop()
    return score

def spelregels():
    print("=" * 50)
    print("🎲 Welkom bij Blackjack 🎲")
    print("=" * 50)
    print("Regels:")
    print("- Deler pakt eerst 2 kaarten.")
    print("- Jij mag kaarten blijven pakken (HIT) of stoppen (CALL).")
    print("- Over 21 = verlies ❌")
    print("- Precies 21 = winst 🏆")
    print("- Deler over 21 = winst ✅")
    print("- Hoogste score onder 21 wint.\n")

def toon_status(speler_hand, deler_hand):
    print("\n" + "#" * 50)
    print("🧑 Speler:")
    print(f"Kaarten: {toon_hand(speler_hand)}")
    print(f"Score: {bereken_score(speler_hand)}")
    print("-" * 50)
    print("🤖 Deler:")
    print(f"Kaarten: {toon_hand(deler_hand)}")
    print(f"Score: {bereken_score(deler_hand)}")
    print("#" * 50 + "\n")

def bewaar_leaderboard(naam, score):
    scores = []
    if os.path.exists("leaderboard.txt"):
        with open("leaderboard.txt", "r") as f:
            for lijn in f:
                try:
                    speler, punten = lijn.strip().split(":")
                    scores.append((speler, int(punten)))
                except:
                    continue
    scores.append((naam, score))
    scores.sort(key=lambda x: x[1], reverse=True)
    with open("leaderboard.txt", "w") as f:
        for speler, punten in scores[:5]:
            f.write(f"{speler}:{punten}\n")

def toon_leaderboard():
    print("\n🏆 Leaderboard (Top 5):")
    if os.path.exists("leaderboard.txt"):
        with open("leaderboard.txt", "r") as f:
            for lijn in f:
                try:
                    speler, punten = lijn.strip().split(":")
                    print(f"{speler}: {punten} punten")
                except:
                    continue
    else:
        print("Nog geen scores opgeslagen.")

def main():
    spelregels()
    naam = input("📝 Wat is je naam? ").strip() or "Speler"
    punten = 0
    laatste_ronde_verloren = False

    while True:
        deck = maak_deck()
        speler_hand = []
        deler_hand = []
        sessie_punten = 0

        for _ in range(2):
            speler_hand.append(deck.pop())
            deler_hand.append(deck.pop())

        while True:
            toon_status(speler_hand, deler_hand)
            score = bereken_score(speler_hand)

            if score == 21:
                print("🏆 BLACKJACK! Je wint!")
                sessie_punten = 3
                break
            elif score > 21:
                print("❌ Je bent over de 21. GAME OVER!")
                laatste_ronde_verloren = True
                break

            keuze = input("👉 Kies:\n1.) HIT (kaart pakken)\n2.) CALL (stoppen)\n> ")
            if keuze == "1":
                speler_hand.append(deck.pop())
            elif keuze == "2":
                break
            else:
                print("⚠️ Ongeldige keuze. Probeer opnieuw.")

        while bereken_score(deler_hand) < 17:
            deler_hand.append(deck.pop())

        toon_status(speler_hand, deler_hand)
        s_score = bereken_score(speler_hand)
        d_score = bereken_score(deler_hand)

        if s_score <= 21 and sessie_punten == 0:
            if d_score > 21:
                print("✅ Deler is over de 21. Je wint!")
                sessie_punten = 2
            elif s_score > d_score:
                print("🏆 Je hebt een hogere score. Je wint!")
                sessie_punten = 2
            elif s_score == d_score:
                print("🤝 Gelijkspel!")
                sessie_punten = 1
            elif s_score == 21:
                print("🏆 BLACKJACK! Je wint!")
                sessie_punten = 3
            else:
                print("❌ Deler wint. GAME OVER!")
                laatste_ronde_verloren = True

        punten += sessie_punten

        print(f"📊 Totale punten: {punten}")
        toon_leaderboard()

        opnieuw = input("🔁 Wil je opnieuw spelen? (j/n): ").lower()
        if opnieuw == "j":
            if laatste_ronde_verloren:
                print("🔄 Nieuwe ronde gestart na verlies. Score is gereset.")
                bewaar_leaderboard(naam, punten)
                punten = 0
                laatste_ronde_verloren = False
            else:
                print("🔄 Nieuwe ronde gestart. Score blijft behouden.")
        elif opnieuw == "n":
            bewaar_leaderboard(naam, punten)
            print(f"🎯 Eindscore: {punten} punten. Bedankt voor het spelen!")
            toon_leaderboard()
            break
        else:
            print("⚠️ Ongeldige keuze. Typ 'j' of 'n'.")

if __name__ == "__main__":
    main()