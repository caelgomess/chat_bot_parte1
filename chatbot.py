import os


clientes_cadastrados = []
print('Bem vindo')
while True:
        
        

        lista = ['1- Cadastre-se', '2- Já sou cliente', '3- Sair']
        for i, nome in enumerate(lista):
            print(nome)

        opcao = input('O que vamos realizar hoje? ')
        try:
            if len(opcao) > 1:
                print('Escolha apenas uma opção!')
                opcao = input('O que deseja realizar?  ')
                os.system('cls')
            elif not opcao.isdigit():
                print('Digite apenas números')
                opcao = input('O que deseja realizar?  ')
            os.system('cls')
        except:
            ...
        
    
        if opcao == '1':
            os.system('cls')
            print('Para começarmos a lhe cadastrar, preencha abaixo!')
            cadastro_usuario = input('Digite o seu nome: ')
            os.system('cls')
            cadastro_telefone = input('Digite seu número de telefone com [DDD]: ')
            try:  
                if len(cadastro_telefone) < 11:
                    print('Digite o número correto')
                elif len(cadastro_telefone) > 12:
                    print('Digite o número correto') 
            except:
                ...  
            os.system('cls')
            lista_cidade = ['0- Nova Friburgo - RJ', '1- Bangu - RJ', '2- Cordeiro - RJ', '3- Monnerat - RJ', \
                        '4- Pétropolis - RJ', '5- Teresópolis - RJ' 
                    
                        ]
            for i, listacidade in enumerate(lista_cidade):
                    print(listacidade)

            
            cidade = input('Escolha o número corresponde à sua cidade: ')
            while True:
                try:
                    if len(opcao) > 1:
                        print('Digite apenas um número')
                    cidade_indice = int(cidade)
                    
                except ValueError:
                    print('Digite apenas número.')
                
                 
            #cidade = input('Escolha o número corresponde à sua cidade: ')
                print(f'Parabéns, {cadastro_usuario}. Seu cadastro foi realizado com sucesso! De acordo com os seus Dados.')
                print(f'Nome: {cadastro_usuario}')
                print(f'Telefone: {cadastro_telefone}')
                print('Cidade:',lista_cidade[cidade_indice].split("-")[1].strip())
                clientes_cadastrados.append({
                     'nome': cadastro_usuario, 
                     'telefone': cadastro_telefone, 
                     'cidade': cidade
                }) 

                print('Agora vamos escolher a opção já sou cliente!')
                break

                

                

        elif opcao == '2':
            print('Bem vindo novamente. para darmos continuidade com o seu atendimento precisamos verificar se você já é cliente.')
            cliente_nome = input('Me informe por favor o seu nome: ')
            numero = input('Digite seu número de telefone: ')
            for cliente in clientes_cadastrados:
                 if cliente ['nome'] == cliente_nome and cliente ['telefone'] == numero:
                    print('É um prazer velo novamente,', cliente_nome,'!')
        
    
        elif opcao == '3':
            print('Até logo!')
