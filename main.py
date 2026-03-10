import random
import time
deck = []

suite: tuple = ('Spade','Clubs','Hearts','Diamond')
values: tuple = ('Ace','2','3','4','5','6','7','8','9','10','Jack','Queen','King')
face: tuple = ('Jack','Queen','King')

class hand:
    def __init__(self) -> None: 
        self.card1 = ''
        self.card2 = ''
        self.extra = []

    def __str__(self):
        if self.extra == []:
            return str(self.card1 + ' and ' + self.card2)
        
        else:
            extras: str = str(self.card1 + ', ' + self.card2 + ' ')
            for i in self.extra:
                if self.extra.index(i) == len(self.extra) - 1:
                    extras += ' and ' + str(i)
                else:
                    extras += str(i) + ', '
            return extras


    def draw(self) -> None:
        
        while True:
           self.card1 = random.choice(values) + ' of ' + random.choice(suite)
           if self.card1 not in deck:
               deck.append(self.card1)
               break
        
        while True:
           self.card2 = random.choice(values) + ' of ' + random.choice(suite)
           if self.card2 not in deck:
               deck.append(self.card2)
               break

    def hit(self):
        while True:
           hit_card = random.choice(values) + ' of ' + random.choice(suite)
           if hit_card not in deck:
               deck.append(hit_card)
               self.extra.append(hit_card)
               break
    
    def evaluate(self) -> int:
        total: int = 0
        aces: int = 0

        if self.card1.split()[0] in face:
            total += 10
        else:
            total += values.index(self.card1.split()[0]) + 1
            if values.index(self.card1.split()[0]) == 0:
                aces += 1

        if self.card2.split()[0] in face:
            total += 10
        else:
            total += values.index(self.card2.split()[0]) + 1
            if values.index(self.card2.split()[0]) == 0:
                aces += 1

        if self.extra != []:
            for i in self.extra:
                if i.split()[0] in face:
                    total += 10
                else:
                    total += values.index(i.split()[0]) + 1
                    if values.index(i.split()[0]) == 0:
                        aces += 1

        while aces != 0:
            if total < 12:
                total += 10
                aces -= 1
            else:
                break
        
        return total



player: hand = hand()
dealer: hand = hand()
cont = True

while True:
    bust = False
    player.draw()
    dealer.draw()
    
    print('Dealers card: ',dealer.card1)
    while True:
        print('Your cards: ',player,' totalling ',player.evaluate())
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