'''Sistema de Recomendação de Consumo de Água Diária
O programa solicita ao usuário os seguintes dados:
- Nome - Número do WhatsApp - Peso (em kg) - Altura (em metros)
Com esses dados, o sistema calcula:
O Índice de Massa Corporal (IMC), utilizando a fórmula: IMC = peso / (altura²).
A ingestão diária de água é recomendada, considerando 35ml de água por kg de peso corporal.
Por fim, o programa exibe as informações fornecidas e os resultados dos
cálculos, mostrando: - Nome e número do WhatsApp - Peso e altura - Quantidade
de água recomendada por dia'''
#Desafio 3

#entrada de dados
nome = input('Qual o seu nome: ')
zap = input('Qual o número do seu WhatsApp: ')
peso = float(input('Qual o seu peso em Kg: '))
altura = float(input('Qual a sua altura em metros: '))

#processamento
imc = peso / (altura * altura)
#o nome em caixa alta significa que o valor é constante
MEDIDA_AGUA_KG = 35
agua_recomendada = (peso * MEDIDA_AGUA_KG)/1000

print(f'{nome}, seu número de WhatsApp é {zap}')
print(f'Seu peso é {peso}Kg e sua altura é {altura}m')
print(f'Seu IMC é {imc:.1f}')
print(f'A quantidade de água recomendada é de {agua_recomendada:.1f}L por dia')

