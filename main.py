from console import Console
from jogo import Jogo
from database import inicializar_banco
import time
import os

def clean():
    def screen_clear():
        if os.name == 'posix':
            _ = os.system('clear')
        else:
            _ = os.system('cls')
    
    time.sleep(0.6)
    screen_clear()

def menu():
    clean()
    print("\n***MENU***")
    print("1. Adicionar um novo console;")
    print("2. Listar Consoles;")
    print("3. Atualizar Console;")
    print("4. Deletar Console;")
    print("5. Adicionar novo jogo;")
    print("6. Listar jogos;")    
    print("7. Atualizar jogo;")
    print("8. Deletar Jogo;")
    print("0. Sair")

inicializar_banco()
rep = 0
while rep == 0:
    menu()
    opcao = int(input("\nDigite uma opcao: "))
    match opcao:
        case 1:
            print("\n**Adicionar Console**")
            nomeConsole = input("Nome do Console: ")
            console = Console(nomeConsole)
            console.insert_console()
            print("Console adicionado!")
            input("\nDigite 'ENTER' para continuar...")
        
        case 2:
            print("\n**Listar Consoles**")
            Console.search_console()
            input("\nDigite 'ENTER' para continuar...")
        
        case 3:
            print("\n**UPDATE Console**")
            Console.search_console()
            idConsole = int(input("\nId do Console que deseja atualizar: "))
            novoNome = input("Novo Nome para o Console: ").title() 
            Console.update_console(novoNome, idConsole) 
            print("Console atualizado!")
            input("\nDigite 'ENTER' para continuar...")
        
        case 4:
            print("\n*Deletar Console**")
            Console.search_console()
            idConsole = int(input("\nId do Console que deseja deletar: "))
            Console.delete_console(idConsole)
            print("Console deletado!")
            input("\nDigite 'ENTER' para continuar...")
            
        case 5:
            print("\n**Adicionar Jogo**")
            nomeJogo = input("Nome do Jogo: ")
            anoLancamento = input("Ano de lançamento: ")
            print("Consoles:")
            Console.search_console()
            idConsole = int(input("ID do Console: "))
            jogo = Jogo(nomeJogo, anoLancamento, idConsole)
            jogo.insert_jogo()
            print("Jogo adicionado!")
            input("\nDigite 'ENTER' para continuar...")
            
        case 6:
            print("\n**Listar Jogos**")
            Jogo.search_jogo()
            input("\nDigite 'ENTER' para continuar...")
        
        case 7:
            print("\n**UPDATE Jogo**")
            Jogo.search_jogo()
            idJogo = int(input("\nId do Jogo que deseja atualizar: "))
            
            print("\n1. Nome do Jogo")
            print("2. Ano de Lançamento")
            print("3. ID do Console")
            
            opcao = int(input("\nDigite o número do campo que quer atualizar: "))
            campo = None
            novoValor = None
            
            if opcao == 1:
                campo = 'nomeJogo'
                novoValor = input("Novo Nome do Jogo: ")
            elif opcao == 2:
                campo = 'anoLancamento'
                novoValor = input("Novo Ano de Lançamento: ")
            elif opcao == 3:
                campo = 'consoleId'
                print("\nConsoles:")
                Console.search_console()
                novoValor = int(input("Novo ID do Console: "))
            else:
                print("Opção de campo inválida. Retornando ao menu.")
                input("\nDigite 'ENTER' para continuar...")
                continue

            Jogo.update_jogo(campo, novoValor, idJogo)
            print("Jogo atualizado!")
            input("\nDigite 'ENTER' para continuar...")
        
        case 8:
            print("\n*Deletar Jogo**")
            Jogo.search_jogo()
            idJogo = int(input("\nId do Jogo que deseja deletar: "))
            Jogo.delete_jogo(idJogo)
            print("Jogo deletado!")
            input("\nDigite 'ENTER' para continuar...")

        case 0:
            rep = 1
print("Finalizando...")
time.sleep(2)
