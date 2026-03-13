import random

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
    