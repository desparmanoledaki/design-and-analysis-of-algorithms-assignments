import random

#List of coins in cents
L=[2,5,10,20,50,100,200]
x=[1]
def N(A):

    #Converts euros.cents in cents
    A*=100
        
    A=int(A)
    #Creates a random list of cents of values that contains always 1
    x.extend(random.sample(L,random.randint(0,len(L))))
    Coins=x
    selected_coins=[0 for _ in range(A+1)]
    
    for amount in range(A+1):
        selected_coins[amount]=amount
        for coin in Coins:
            if coin<=amount:
                selected_coins[amount]=min(selected_coins[amount-coin]+1,selected_coins[amount])
                
    return f'The smallest amount of coins with values {Coins} cents used to create {A/100} euros is {selected_coins[A]}'
    
A=float(input('Give an amount of money in form euros.cents:'))
print(N(A))