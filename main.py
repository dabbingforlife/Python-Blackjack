import random
import time
import card




player: card.hand = card.hand()
dealer: card.hand = card.hand()

while True:
    bust = False
    player.draw()
    dealer.draw()

    player.extra = []
    dealer.extra = []
    
    print('Dealers card is ',dealer.card1)
    
    while True:
        print('Your cards are ',player,' totalling ',player.evaluate())
        time.sleep(2)
    
        print('\n1. Hit')
        print('2. Stand')
        
        choice = eval(input('Choose your move: '))
        while choice not in [1,2]:
            choice = eval(input('Choose a valid move: '))

        if choice == 1:
            player.hit()
            if player.evaluate() > 21:
                print('\nYou bust')
                bust = True
                break
            elif player.evaluate() == 21:
                print('21')
                break
        else:
            break
        
        


    if bust:
        time.sleep(1)
        print('Dealer wins')
    
    else:
        print('\nYour cards are ',player,' totalling ',player.evaluate())
        time.sleep(3)
        print('The dealers cards are ',dealer,' totalling ',dealer.evaluate())
        time.sleep(3)

        while dealer.evaluate()<17:
            if dealer.extra == []:
                print('\nDealer must hit\n')
            else:
                print('\nDealer must hit again\n')
            dealer.hit()
            time.sleep(2)
            print(dealer,' totalling ',dealer.evaluate())
            time.sleep(2)

        if dealer.evaluate() < player.evaluate() or dealer.evaluate() > 21:
            print('\nYou won')

        elif dealer.evaluate() > player.evaluate():
            print('\nDealer won')

        else:
            print('\nTie')
   
    play = input('\nContinue playing?(Y/N): ')
    
    while play not in "YyNn":
        play = input('\nContinue playing?(Y/N)')
    
    if play in 'Nn':
        break
    print('\n')