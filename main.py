#Simulador de Radar de Velocidade

def verificar_velocidade(velocidade):
    limite = 80

    if velocidade <= limite:
        print("Veículo dentro do limite permitido.")
    else:
        excesso = velocidade - limite
        multa = excesso * 7

        print("Veículo multado!")
        print(f"Velocidade excedida em {excesso:.1f} km/h")
        print(f"Valor estimado da multa: R$ {multa:.2f}")


velocidade = float(input("Digite a velocidade do veículo (km/h): "))

verificar_velocidade(velocidade)