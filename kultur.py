import os
os.system ('cls')

print('Svara med "Ja" eller "Nej" på frågorna!')

while True:
    q1 = input("Fråga 1: Räknas ada lovelace som den första programmeraren? Svar: ")
    if q1 == "Ja" or q1 == "ja":
        print("Helt rätt, vidare till nästa fråga!")
        break
    else:
        print("Fel svar, prova igen!")
        break

while True: 
    q2 = input("Fråga 2: Är Grace Hopper grundaren av programmeringsspråket COBOL? Svar: ")
    if q2 == "Ja" or q2 == "ja":
        print("Helt rätt, vidare till nästa fråga!")
        break
    else:
        print("Fel svar, prova igen!")
        break

while True: 
    q3 = input("Fråga 3: Användes hålkort för att programmera det första datorerna? Svar: ")
    if q3 == "Ja" or q3 == "ja":
        print("Helt rätt, vidare till nästa fråga!")
        break
    else:
        print("Fel svar, prova igen!")
        break

while True:
    q4 = input("Fråga 4: Stämmer påståendet? Det var främst män som jobbade som programmerare förr men nu är det mer kvinnor som är programmerare. Svar: ")
    if q4 == "Nej" or q4 == "nej":
        print("Helt rätt, vidare till nästa fråga!")
        break
    else:
        print("Fel svar, prova igen!")
        break

while True:
    q5 = input("Fråga 5: Används programmering för att analysera data inom sjukvård? Ditt svar:")
    if q5 == "Ja" or q5 == "ja":
        print("Helt rätt, du är nu klar med alla frågor!")
        break
    else:
        print("Fel svar, prova igen!")
        break