sal = float(input("Digite seu salario: R$"))

filho = int(input("Quantos filhos o funcionario tem?"))

bonus = 0

if sal < 2000:
    
    bonus = sal * 0.15
    
apf = filho * 200

saltotal = sal + bonus + apf

print(f"salario = RS {sal}")

print(f"bonus = RS {bonus}")

print(f"por filho = RS {apf}")

print(f"salario total = RS {saltotal}")

