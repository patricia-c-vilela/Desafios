"""Crie um programa em Python que receba três notas de um estudante, calcule a média 
aritmética dessas notas e exiba a situação do aluno de acordo com os seguintes critérios:
Se a média for maior ou igual a 7.0, o aluno está aprovado.
Se a média for maior ou igual a 3.0 e menor que 7.0, o aluno está em Recuperação.
Se a média for menor que 3.0, o aluno está reprovado."""
#Desafio 1

nota1 = float(input('Digite a primeira nota: '))
nota2 = float(input('Digite a segunda nota: '))
nota3 = float(input('Digite a terceira nota: '))

media = (nota1 + nota2 + nota3) / 3

if media >= 7:
    print(f'Sua média é {media:.1f}. Você está Aprovado(a)')

elif media <=3:
    print(f'Sua média é {media:.1f}. Você está Reprovado(a)')

else:
    print(f'Sua média é {media:.1f}. Você está em Recuperação')