# importa as bibliotecas internas
import os 

# importa o seu código
from models import PessoaFisica, PessoaJuridica

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

    def main():
        #instanciar os objetos
        usuario = PessoaFisica(nome="",cpf="", telefone="", email="")
        empresa = PessoaJuridica(nome_fantasia="", cnpj="", telefone="", email="")

        limpar
        
        #entrada de dados do usuário
        usuario.nome = input("Informe o nome do usuario: ").strip().title()
        usuario.cpf = input("Informe o CPF do usuário: ").strip()
        usuario.email = input("Informe o e-mail do usuário: ").strip().lower()
        usuario.telefone = input("Informe o telefone do usuário: ").strip()

        limpar()

        #entrada de dados da empresa
        empresa.nome_fantasia = input("Informe o nome da empresa: ").strip().capitalize()
        empresa.cnpj = input("Infome o cnpj da empresa: ").strip()
        empresa.telefone = input("Informe o telefone da empresa: ").strip()
        empresa.email = input("Informe o e-mail da empresa: ").strip().lower()

        limpar()

        #exibe is dados
        print(f"{'-'*20} DADOS DO USUÁRIO {'-'*20}\n")
        usuario.exibir_dados()
        print(f"{'-'*20} DADOS DA EMPRESA {'-'*20}\n")
        empresa.exibir_dados()



    if __name__=="__main__":
        main()

