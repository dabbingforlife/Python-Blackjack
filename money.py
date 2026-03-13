player_money: int = 0
bet: int = 0

def reset():
    player_money = 1000

def display_money():
    print("You have ",player_money)

def bid():
    display_money()
    bet = eval(input("Enter amount to bet: "))



