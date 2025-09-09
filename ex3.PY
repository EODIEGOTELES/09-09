km_saida = float(input("KM de saída: "))
km_chegada = float(input("KM de chegada: "))
h_saida = float(input("Hora de saída (em horas, ex: 14.5 p/ 14h30): "))
h_chegada = float(input("Hora de chegada (em horas, ex: 16.0 p/ 16h00): "))

distancia = km_chegada - km_saida
tempo = h_chegada - h_saida if h_chegada > h_saida else (24 - h_saida) + h_chegada
vel = distancia / tempo

print(f"Velocidade média: {vel:.1f} km/h")

if vel > 80:
    print(f"Multa: R$ {(vel-80)*5:.2f}")
else:
    print("Sem multa.")