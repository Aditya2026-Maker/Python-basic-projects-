import random

def roll():
    min_value=1
    max_value=6
    roll =random.randint(min_value,max_value)
    return roll

while True:
    players= input("Enter your players number (2-4): ")
    if players.isdigit():
        players= int(players)
        if 2<= players <= 4:
            break
        else:
            print("Players must be between (2,4)")
    else:
        print("INVALID INPUT!!")

max_score= 50
players_scores= [0 for _ in range(players)]

while max(players_scores) <= max_score:
    for player_idx in range(players):
        print("\nPlayer number", player_idx +1, "has just started his turn ")
        print("your total score is", players_scores[player_idx], "\n")
        current_score=0

        while True:
            should_roll = input("would you roll the dice (y)? ")
            if should_roll.lower() != "y":
                break

            value= roll()
            if value==1:
                print("you rolled 1!! turn done!!")
                current_score=0
                break
            else:
                current_score+=value
                print("you rolled a: ",value)

            print("your players score is: ",current_score)
            if players_scores[player_idx] >= 50:
                break

        players_scores[player_idx] += current_score
        print("your total scores is ",players_scores[player_idx])

max_score= max(players_scores)
winning_idx= players_scores.index(max_score)
print("player number", winning_idx+1, 
    " is the winner with the score of: ", max_score)