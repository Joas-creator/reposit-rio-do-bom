import os

from models import Conta

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

def main():
    cc = Conta(titular="", cpf="", agencia="", n_conta="", saldo=0.0)
    
    limpar()

    cc.titular = input("Informe o nome do titular da conta: ").strip().title
    cc.cpf = input("Informe o CPF do titular da conta: ").strip()
    
    limpar()

    while True:
        #exibir menu de opções
        print("1 - Consultar saldo da conta")
        print("2 - Depositar valor da conta")
        print("3 - Sacar valor da conta")
        print("4 - Sair do programa")
        opcao = input("Escolha a opção desejada: ").strip()
        
        limpar()

        match opcao:
            case "1":
                cc.consultar_saldo()
                continue
            case "2":
                valor = float(input("Informe o valor do deposito: R$ ").replace(",", "."))
                if valor > 0:
                    print("Deposito efetuado com sucesso.")
                    print(f"Saldo atual: R$ {cc.depositar(valor):.2f} ")
                else:
                    print("Valor do deposito inválido.")
                    continue
            case "3":
                valor = float(input("Informe o valor do saque: R$ ").replace(",", "."))
                if valor >  0:
                    if cc.saldo > valor:
                          print("Saque efetuado com sucesso.")
                          print(f"Saldo atual: R$ {cc.sacar(valor):.2f}")
                    else:
                     print("Saldo insufuciente.")
                else: 
                     print("Valor do saque é válido.")
            
            case "4":
                print("programa encerrado.")
                break
            case _:
                print("opção inválida.")
                continue


if __name__=="__main__":
    main()