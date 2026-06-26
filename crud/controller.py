import os

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

def cadastrar(session, Pessoa):
    try:
        nome = input("Iforme o nome: ").strip().title()
        cpf  = input("informe o CPF: ").strip()
        email = input("Informe o e-mail: ").strip().lower()

        pessoasCpf = session.query(Pessoa).filter(Pessoa.cpf.like(cpf)).all()
        pessoasEmail = session.query(Pessoa).filter(Pessoa.email.like(email)).all()

        if cpf in [pessoa.cpf for pessoa in pessoasCpf]:
           return "CPF já cadastrado."
        elif email in [pessoa.email for pessoa in pessoasEmail]:
         return "E-mail já cadastrado."
        else:
            nova_pessoa = Pessoa(nome=nome, cpf=cpf, email=email)

        session.add(nova_pessoa)
        session.commit()

        return f"{nova_pessoa} Cadastrado com sucesso."

         


    except Exception as e:
        print(f"Não foi possível cadastrar")

def listar(session, Pessoa):
    try:
        pessoas = session.query(Pessoa).all()

        print(f"Pessoas cadastradas: \n")
        for pessoa in pessoas:
            print(f"ID: {pessoa.id_pessoa}")
            print(f"Nome: {pessoa.nome}")
            print(f"CPF: {pessoa.cpf}")
            print(f"E-mail: {pessoa.email}")
            print(f"\n {'-' *40}\n")
    
    except Exception as e:
              print(f"não foi possível listar. {e}")

def atualizar(session, Pessoa):
    id_pessoa = ""
    nome = ""
    cpf = ""
    email = ""
                  
    try:
       print("Escolha o campo que deseja pesquisar:")
       print("1 - ID")
       print("2 - CPF")
       print("3 - E-mail")
       print("4 - Retornar")

       pesquisar = input("Qual o campo desejado? ").strip()

       limpar()

       match pesquisar:
           case "1":
               id_pessoa = input("informe o id a pesquisar: ").strip()
               pessoa = session.query(Pessoa).filter_by(id_pessoa=id_pessoa).first()

           case "2":
               cpf = input("Informe o CPF a pesquisar: ").strip()
               pessoa = session.query(Pessoa).filter_by(cpf=cpf).first()
           case "3":
               email = input("Informe o E-mail desejado: ").strip().lower()
               pessoa = session.query(Pessoa).filter_by(email=email).first()
           case "4":
               return ""
           case _:
               return "Opção inválida" 
       if pessoa:
          limpar
          while True:
              print(f"ID: {pessoa.id_pessoa}")
              print("Qual campor deseja alterar?")
              print(f"1 - Nome: {pessoa.nome}")
              print(f"2 - CPF: {pessoa.cpf}")
              print(f"3 - E-mail: {pessoa.email}")
              #TODO: continuar na próxima aula
    except Exception as e:
        print(f"Não foi possível alterar os dados. {e}")
                  