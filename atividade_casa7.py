#Algoritmo que receba as horas trabalhadas e o valor da hora, calcule o salario e mostre o resultado.

horas_trabalhadas = float(input("Digite as horas trabalhadas: "))
valor_hora = float(input("Digite o valor da hora: "))
salario = horas_trabalhadas * valor_hora
print("O salário é: R$", salario)
