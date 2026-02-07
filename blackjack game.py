import random 
import os
import sys


kort = [1, 2, 3, 4, 5, 6, 7, 8 , 9, 10, 11]


def rensa():
    os.system("cls")


def blackjack():
    while True:
        spelare = random.sample(kort, 2)
        dealer = random.sample(kort, 2)

        print("Välkommen till ett enkelt spel av BJ")
        print()
        print("1. Spela")
        print("Valfri knapp för att avsluta")
        print()
        val = input(":")
        if val == "1":
            rensa()
            print("Du fick: ", spelare)
            print("Du har totalt: ", sum(spelare))
            print()
            print("Dealern fick: ", dealer)
            print("Totalt har dealern: ", sum(dealer))
            while True:
                print()
                spelaval = input("H för hit / S för Stopp: ").lower()
                if spelaval == "h":
                    
                    dra_upp_kort = random.choice(kort)
                    spelare.append(dra_upp_kort)
                    print()
                    print("Du fick:", dra_upp_kort)
                    print("Du har: ", spelare)
                    print("Du har totalt:", sum(spelare))
                    if sum(spelare) == 21:
                        print()
                        print("BLACKJACK!!")
                        break
                    elif sum(spelare) > 21:
                        print()
                        print("Bust!")
                        break
                elif spelaval == "s":
                    while sum(dealer) < 17:
                        dra_upp_kort = random.choice(kort)
                        dealer.append(dra_upp_kort)
                        print()
                        print("Dealern drog...", dra_upp_kort)
                        print("Dealern har: ", dealer)
                        print("Dealern Totalt: ", sum(dealer))
                    if sum(dealer) > 21:
                        print()
                        print("Dealern Bustar!.. Du vinner!")
                        break
                    elif sum(spelare) > sum(dealer):
                        print()
                        print("Du Vinner")
                        break
                    elif sum(spelare) < sum(dealer):
                        print()
                        print("Dealern Vinner")
                        break
                    else:
                        print()
                        print("PUSH")
                        break
                    
                    input("Tryck för att starta om")
        else:
            sys.exit()

blackjack()
                         






            
        
        
        