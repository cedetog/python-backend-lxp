from random import randint


print("ЧЕГО СКАЗАТЬ-ТО ХОТЕЛ, МИЛОК?!")
goodbyes = 0
last_year = 0

while goodbyes < 3:
    phrase = input("> ")
    if phrase == "ПОКА!":
        goodbyes = goodbyes + 1
    else:
        goodbyes = 0

    if goodbyes == 3:
        print("ДО СВИДАНИЯ, МИЛЫЙ!")
    elif phrase.isupper():
        year = randint(1930, 1950)
        while year == last_year:
            year = randint(1930, 1950)
        print("НЕТ, НИ РАЗУ С", year, "ГОДА!")
        last_year = year
    else:
        print("АСЬ?! ГОВОРИ ГРОМЧЕ, ВНУЧЕК!")
