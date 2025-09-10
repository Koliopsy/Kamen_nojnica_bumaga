import random


spisok = ["К","Н","Б"]

pobeda = 0

while pobeda < 3:
    bot = random.choice(spisok)

    print(bot)
    
    igrok = input("Введите К/Н/Б")
    if igrok == "К" and bot == "Н":
        print("Ти победил")
        pobeda=pobeda + 1
    elif igrok == "Н" and bot == "Б":
        print("Ти победил")
        pobeda=pobeda + 1
    elif igrok == "Б" and bot == "К":
        print("Ти победил")
        pobeda=pobeda + 1
    elif igrok == "К" and bot == "Б":
        print("Ти Проиграл")
    elif igrok == "Н" and bot == "К":
        print("Ти Проиграл")
    elif igrok == "Б" and bot == "Н":
        print("Ти Проиграл")
    elif igrok == bot:
        print("НИЧЬЯ")
