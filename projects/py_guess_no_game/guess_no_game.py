import random

difficulty = {
    "easy": {"range": (1, 5), "round": 5},
    "medium": {"range": (1, 20), "round": 10},
    "hard": {"range": (1,50), "round": 10},
    "ultra": {"range": (1, 100), "round": 5}
}

while True:
    print("__________________________________________________________________________________________________")
    print("NUMBER GUESSING GAME")
    print("Difficulty: easy 1-5: 5 round, medium 1-20: 10 rounds, hard 1-50: 10 rounds, ultra 1-100: 5 rounds")
    print("__________________________________________________________________________________________________")
    pick_diff = input("chose difficulty: (easy/medium/hard/ultra) ")

    if pick_diff in difficulty:
        start_range, end_range = difficulty[pick_diff]["range"]
        round_limit = difficulty[pick_diff]["round"]
    else:
        print("chose correct difficulty")
        continue
        
    # s = range(start_range, end_range) # na potrzeby testów manualnych----------------------------------------
    n = random.randint(start_range, end_range)
    round = 0
    
    while True:

        # print(s)  # na porzeby testow manualnych-------------------------------------------------------------
        # print("n= ", n) # na potrzeby testow manualnych------------------------------------------------------

        try:
            user_answer = int(input("Your guess? "))
        except ValueError:
            print("Declare valid number")
            continue

        if round < round_limit:

            if n == user_answer:
                round += 1
                print(f"|| ROUND: {round} || YOU WIN! ||")
                choice = input("Continue? (y/n): ").lower()
                if choice == "y":
                    round = 1
                    break  
                elif choice == "n":
                    exit()  
                else:
                    print("Try again, write 'y' or 'n'")
                                
            elif n < user_answer:
                round += 1
                print(f"|| ROUND: {round} || {user_answer} > ? ||") 

            elif n > user_answer:
                round += 1
                print(f"|| ROUND: {round} || {user_answer} < ? ||")
        else:
            print("GAME OVER")
            choice = input("Continue? (y/n): ").lower()
            if choice == "y":
                round = 1
                break  
            elif choice == "n":
                exit()  
            else:
                print("Try again, write 'y' or 'n'")

        



        

