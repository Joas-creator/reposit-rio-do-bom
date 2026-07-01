from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from models import criar_tb_pessoa
from controller import limpar, cadastrar, listar, atualizar, deletar, exportar_exel

def main():
    engine = create_engine("sqlite:///crud/database/db_crud.db")
    Base = declarative_base()
    Pessoa = criar_tb_pessoa(engine, Base)
    Session = sessionmaker(bind=engine)
    session = Session()

    limpar()

    while True:
        # menu
        print("o - Sair do programa")
        print("1 - Cadastrar pessoa")
        print("2 - Listar pessoas")
        print("3 - Atualizzar dados")
        print("4 - Deletar pessoa")
        print("5 - exportar para Exel")

        opcao = input("Informe o opção desejada: ").strip()

        limpar()

        match opcao:
            case "0":
                print("Programa encerrado")
                break
            case "1":
                print(cadastrar(session, Pessoa))
                continue
            case "2":
                listar(session, Pessoa)
                continue
            case "3":
                print(atualizar(session, Pessoa))
            
                continue
            case "4":
                print(deletar(session, Pessoa))
                continue
            case "5":
                print(exportar_exel(session, Pessoa))
                continue
            
            case _:
                print("Opção inválida.")
                continue
               


            
            


if __name__ == "__main__":
    main()