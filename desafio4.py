'''Descrição inicial do Sistema Folha de Pagamento.
Qual o valor recebido por hora trabalhada?
Qual a quantidade de horas trabalhadas no mês?
Calcule:
● Salário Bruto (valor da hora X horas trabalhadas);
● Desconto do Imposto de Renda (X%);
● Desconto do INSS (X%);
● Desconto do Sindicato (5%);
● Salário Líquido (Salário Bruto - soma dos descontos).
Apresente o resultado no seguinte formato:
● + Salário Bruto : R$ xxxx.xx
● - IR (11%) : R$ xxxx.xx
● - INSS (8%) : R$ xxxx.xx
● - Sindicato (5%) : R$ xxxx.xx
● - = Salário Líquido : R$ xxxx.xx
Nova implementação.
● Adicionar a variável nome do funcionário
● Pesquisar sobre alíquota IR e INSS
● Implementar o cálculo do IR e do INSS
● Implementar as restrições nos campos, estes não podem estar vazios ou em
branco.
● Criar as funções (cadastrar, excluir, alterar, listar)
● O programa deve funcionar tantas vezes quanto for necessário.
Sistema Folha de Pagamento
● O programa deve oferecer uma opção para o usuário listar todos os
funcionários cadastrados.
● O programa deve disponibilizar uma opção para o usuário sair do Sistema.
● Ao final, exibir a mensagem: Programa finalizado com sucesso!!!'''

valor_hora = float(input('Qual o valor da sua hora trabalhada: '))
quant_hora = float(input('Qual a quantidade de horas trabalhadas por mês: '))

sal_bruto = valor_hora * quant_hora
desc_ir = sal_bruto * 0.11
desc_inss = sal_bruto * 0.08
desc_sind = sal_bruto * 0.05
sal_liq = sal_bruto - desc_ir - desc_inss - desc_sind

print(f'+ Salário Bruto: R${sal_bruto}')
print(f'- IR (11%): R${desc_ir}')
print(f'- INSS (8%): R${desc_inss}')
print(f'- Sindicato (5%): R${desc_sind}')
print(f'Salário Líquido: R$ {sal_liq}')