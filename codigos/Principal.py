from Fila import fila

chamados = fila()
aberto = fila()
andamento = fila()
concluido = fila()
priorizado = fila()

class erroPrioridade(Exception):
    pass

def menu():
    while True:
        opcao = input('\nSelecione uma opção - 1: inserir chamado - 2: priorizar chamado - 3: modificar prioridade - 4: kanban: ')
        match opcao:
            case '1':
                inserir_chamado()
            case '2':
                priorizar_chamado()
            case '3':
                modificar_prioridade()
            case '4':
                todo()
            case _:
                print('opção inválida')

def inserir_chamado():
    chamado = {}
    chamado['issue'] = input('insira um chamado: ')
    chamados.enqueue(chamado)
    chamados.ver()

def priorizar_chamado():
    if not chamados.vazio():
        chamado = chamados.dequeue()
        try:
            chamado['prioridade'] = input('selecione uma prioridade: comum - medio - alto - urgente: ')
            if chamado['prioridade'] not in ['comum', 'medio', 'alto', 'urgente']:
                raise erroPrioridade('Prioridade inválida')
            
            priorizado.enqueue(chamado)
            print("Chamado priorizado com sucesso!")
            
        except erroPrioridade as e:
            print(f'erro: {e}. O chamado retornou para a fila de triagem.')
            chamados.enqueue(chamado)
    else:
        print("Não há chamados para priorizar no momento.")

def modificar_prioridade():
    modificar = input('Insira o chamado (texto do problema) a mudar a prioridade: ')
    achou = False
    
    for chamado in priorizado.elementos:
        if chamado['issue'] == modificar:
            nova_prioridade = input('nova prioridade (comum - medio - alto - urgente): ')
            
            if nova_prioridade in ['comum', 'medio', 'alto', 'urgente']:
                chamado['prioridade'] = nova_prioridade
                print("Prioridade modificada com sucesso!")
            else:
                print("Prioridade inválida. Operação cancelada.")
                
            achou = True
            break
            
    if not achou:
        print("Chamado não encontrado na fila de priorizados.")

def todo():
    print('\naberto - 1 | em andamento - 2 | concluído - 3')
    opcao = input('escolha uma opção para inserção na tabela: ')
    match opcao:
       case '1':
            if not priorizado.vazio():
                chamado = priorizado.dequeue()
                aberto.enqueue(chamado)
            else:
                print('Não há chamados priorizados disponíveis.')
       case '2':
            if not aberto.vazio():
                chamado = aberto.dequeue()
                andamento.enqueue(chamado)
            else:
                print('aberto está vazio')
       case '3':
            if not andamento.vazio():
                chamado = andamento.dequeue()
                concluido.enqueue(chamado)
            else:
                print('andamento está vazio')
            
    print("\n--- STATUS ATUAL ---")
    print("Aberto:")
    aberto.ver()          
    print("Em Andamento:")
    andamento.ver()
    print("Concluído:")
    concluido.ver()

menu()