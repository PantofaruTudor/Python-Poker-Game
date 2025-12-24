
class Card():
    def __init__(self,suit,rank):
        self.suit = suit
        self.rank = rank


class ply():

    def __init__(self):
        self.deck = []
    def add(self,card):
        self.deck.append(card)
    def show(self):    
        print(self.deck[2].rank)
    

Players = []
pl1 = ply()

a = []

n = 3
m = 10
for row in range(n):  #AICI AM TESTAT CUM CONSTRUIESC O MATRICE
    b = [0 for _ in range(m)]
    a.append(b)

for row in range(n):
    for column in range(m):
        print(a[row][column],end = " ")
    print()
"""
pl1.add(Card('a',21))
pl1.add(Card('a',16))
pl1.add(Card('a',11))
pl1.add(Card('a',140))
#TREBUIE SA IMI DAU SEAMA CU INTRU IN CLASE SI SORTEZ DECKURILE CA DACA  NU POT AM MURIT........)
pl1.show()
Players.append(pl1)
print(len(Players))
print(Players[0].show(), Players[0].deck.rank)
"""


        


import random
ls = ['12', '111', '22' , '2222']

for i in range(4):
    print(ls[i],end=" ")
print()
if '22' in ls:
    print("gasit")
random.shuffle(ls)
#print(ls)

x = '69'
ls.insert(2,x)


"""
test = [1,2,3,4,5,6]

for i in reversed(test):
    if i == 4 or i ==2:
        print(i)"""


"""
t = test
def schimbare_vector(v):
    v[1] = 333
    v[2] = "muie"

schimbare_vector(t)
print(test)
print(t)"""


"""
l1 = [4,6,10,12,13]
l2 = [5, 11]
l3 = []
i = 0
j = 0 
n = len(l1)
m = len(l2)
while i != n and j != m:
    if l1[i] <= l2[j]:
        l3.append(l1[i])
        i += 1
    else:
        l3.append(l2[j])
        j += 1

while i < n:
    l3.append(l1[i])
    i +=1 
for i in range(2,7):
    print(l3[i])

print(l3)"""#AICI AM FACUT INTECLASAREA CELOR DOUA DECKURI


"""
pot = 100
bet = 2
response = 55
try:
    pot -= bet
    print(pot)
except response == 55: 
    print("You cant do this")"""

    

"""
class Players():
    lista = []
    def __init__(self,active,budget):
        self.active = active
        self.budget = budget
    def in_list(self,lista):
        lista.append(self)
    
lista = []
barbu = Players(True,100)
andre = Players(False,200)
tudor = Players(True, 2000)
aaaa = Players(True,11)
tudor.in_list(lista)
andre.in_list(lista)
aaaa.in_list(lista)
barbu.in_list(lista)

lista[i].active
for i in range(4) and if lista[i].active == False
"""
