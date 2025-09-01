'''Implementar um Sistema de Agenda de Tarefas
Um Laço para cadastrar várias Tarefas (while).
Sugestão: Utilizar uma lista e a função append para armazenar os dados.'''
#Desafio 2

tarefas = [] 

while True:
    print('--- Agenda de Tarefas ---')
    tarefa = input('Digite 1 para sair ou digite a tarefa que deseja adicionar: ')

    if tarefa == "1":
        break
    
    tarefas.append(tarefa) 
    print('Tarefa adicionada com sucesso!')

print('Lista de Tarefas:')
i = 1  
for t in tarefas:
    print(f"{i}- {t}")
    i += 1