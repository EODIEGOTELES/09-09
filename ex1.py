import random
aleatorio = random.randint (1,10) 
numero =  int(input("digite um numero: "))
if numero == aleatorio:
    print ("voce acertou")
else:
    print("você errou")

print (f"Meu numero era {aleatorio}")