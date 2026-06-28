#Algoritmo que receba altura e peso, mostre o resultado do IMC.
altura = float(input("Digite sua altura em metros: "))
peso = float(input("Digite seu peso em kg: "))
imc = peso / (altura ** 2)
print("O resultado do seu IMC é: ", imc)
