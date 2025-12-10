import os


restaurantes_adicionados = [{'nome':'Mama Mia', 'categoria':'Italiana', 'ativo':True},
                            {'nome':'Sushi House', 'categoria':'Japonesa', 'ativo':False},
                            {'nome':'Burger Town', 'categoria':'Fast Food', 'ativo':True}
]


def exibir_titulo():
   '''
    Função para exibir o título do sistema
   '''  
   print('Sabor Express\n')

def exibir_menu():
    '''Função para exibir o menu principal do sistema
    Docstring for exibir_menu
    '''


    print('1.Cadastrar Restaurante')
    print('2.Listar Restaurantes')
    print('3.Ativar Restaurante')
    print('4.Sair\n')
      
def fechar_programa():
    '''
    Docstring for fechar_programa
    '''

    os.system('cls')
    print('Fechando o programa. Até mais!')

def opc_ivalida():

    '''
    Docstring for opc_ivalida
    '''

    print('Opção inválida. Tente novamente.\n')

    retorne_para_menu()

def sub_titulo(texto):
    '''
    Docstring for sub_titulo
    
    :param texto: Description
    '''
    os.system('cls')
    print(f'{texto}\n')

def cadastrar_restaurante():
    '''Cadastrar um novo restaurante na lista de restaurantes_adicionados
    
    Inputs 
    - nome: Nome do restaurante a ser cadastrado
    - categoria: Categoria do restaurante a ser cadastrado

    Outputs
    - Adiciona o restaurante na lista restaurantes_adicionados com status inativo
    - Mensagem de sucesso no cadastro

    '''

    sub_titulo('Cadastrar Restaurante')
    nome = input('Nome do Restaurante: ')
    categoria = input(f'Categoria do Restaurante {nome}: ')

    # Cria um dicionário com os dados do restaurante
    dados_restaurante = {'nome': nome.title(), 'categoria': categoria, 'ativo': False}
    
    # Adiciona o restaurante à lista
    restaurantes_adicionados.append(dados_restaurante)
    
    print('\nRestaurante cadastrado com sucesso!\n')
    retorne_para_menu()

def listar_restaurantes():

    '''Lista todos os restaurantes cadastrados na lista de restaurantes_adicionados
    Outputs
        - Exibe o nome, categoria e status (ativo/inativo) de cada restaurante na lista restaurantes_adicionados

    '''

    sub_titulo('Lista de Restaurantes Cadastrados')

    for restaurante in restaurantes_adicionados:

        nome_restaurante = restaurante['nome']
        categoria_restaurante = restaurante['categoria']
        status_restaurante = 'Ativo' if restaurante['ativo'] else 'Inativo' 

        print(f'- {nome_restaurante} | Categoria: {categoria_restaurante} | Status: {status_restaurante}')
    
    retorne_para_menu()

def alternar_status_restaurante():

    '''Ativa ou desativa um restaurante na lista de restaurantes_adicionados

    Inputs
        - nome_restaurante: Nome do restaurante a ser ativado/desativado

    Outputs
        - Altera o status do restaurante na lista restaurantes_adicionados
        - Mensagem de sucesso na alteração do status
        - Mensagem de erro se o restaurante não for encontrado

    '''

    sub_titulo('Ativar/Desativar Restaurante')
    nome_restaurante = input('Digite o nome do restaurante que deseja ativar/desativar: ').title()
    encontrado = False

    for restaurante in restaurantes_adicionados:
        if restaurante['nome'] == nome_restaurante:
            encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem_status = 'ativado' if restaurante['ativo'] else 'desativado'
            print(f'\nRestaurante {nome_restaurante.ljust(20)} foi {mensagem_status} com sucesso!\n')
            break

    if not encontrado:
        print(f'\nRestaurante {nome_restaurante} não encontrado.\n')

    retorne_para_menu()

def escolher_opcao():
    
    '''Gerencia a escolha da opção do menu principal do sistema
    1. Cadastrar Restaurante
    2. Listar Restaurantes
    3. Ativar Restaurante
    4. Sair'''

    opc_escolhida = input('Escolha uma opção: ')
    print('Você escolheu a opção:', opc_escolhida)
    #print(f'Você escolheu a opção: {opc_escolhida}')

    if opc_escolhida == '1':
        cadastrar_restaurante()
    elif opc_escolhida == '2':
        listar_restaurantes()
    elif opc_escolhida == '3':
        alternar_status_restaurante()
    elif opc_escolhida == '4':
        fechar_programa()
    else:
        opc_ivalida()
    
def retorne_para_menu():
    '''Retorna ao menu principal após a conclusão de uma ação
    '''

    input('Pressione Enter para retornar ao menu principal...')
    main()

def main():
    '''Função principal do sistema Sabor Express'''


    os.system('cls')
    exibir_titulo()
    exibir_menu()
    escolher_opcao()


if __name__ == '__main__':
    main()