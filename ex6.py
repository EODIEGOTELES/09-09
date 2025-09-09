a = int(input("digite o primeiro valor "))
b = int(input("digite o segundo valor "))
c = int(input("digite o terceiro valor "))

if (a + b > c ) and (a + c > b ) and (b + c > a):
    print(" As retas PODEM formar um triângulo!")

else:
    print(" As retas não podem formar um triângulo")    