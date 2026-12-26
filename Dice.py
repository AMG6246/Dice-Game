from random import randint
player_point=100
print(f"You have {player_point} points.")

while player_point >0:
    user_bet=int(input("Enter your bet: "))
    user_number=int(input("your number (2-12): "))

    dice_1=randint(1,6)
    dice_2=randint(1,6)
    result=dice_1 + dice_2

    print(f'The dice are {dice_1} and {dice_2} the sum is {result}')
    if result == user_bet:
        player_point = player_point + user_bet * 4
        print(f"You got it {4 * user_bet}")

        print(f"Your balance {player_point}")
        answer = input("Finish the game? (yes/no)")
        if answer == "yes":
            print(f"Game Over, Your result {player_point}")
            break

    elif result > 7 and user_number > 7:
        player_point = player_point + user_bet
        print(f"you win {user_bet}")
        print(f"You have {player_point}")
        answer = input("Finish the game? (yes/no)")

        if answer == "yes":
            print(f"Game Over, Your result {player_point}")
            break

    elif result < 7 and user_number < 7:
        player_point = player_point + user_bet
        print(f"you win {user_bet}")
        print(f"You have {player_point}")
        answer = input("Finish the game? (yes/no)")

        if answer == "yes":
            print(f"Game Over, Your result {player_point}")
            break
    else:
        print(f"you lose {user_bet}")
        player_point = player_point - user_bet
        print(f"You have {player_point}")
        answer = input("Finish the game? (yes/no)")
        if answer == "yes":
            print(f"Game Over, Your result {player_point}")
            break