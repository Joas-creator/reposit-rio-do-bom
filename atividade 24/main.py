class aluno:
    def __init__(self, matricula_aluno, nome, cpf, email,):
        self.matricula_aluno = matricula_aluno
        self.nome = nome 
        self.cpf = cpf 
        self.email = email

    def dados_aluno(self):
         print(f"\n{'-'*20} DADOS DO ALUNO {'-' *20}\n")
         print(f"matricula_aluno: {self.matricula_aluno}") 
         print(f"nome: {self.nome}")
         print(f"cpf: {self.cpf}")
         print(f"email: {self.email}")
        
    def exibir_dados(self):
        print(f"Matricula_aluno {self.matricula_aluno}")   
        print(f"Nome {self.nome}")   
        print(f"CPF {self.cpf}")   
        print(f"E-mail {self.email}")   
           
    def main():
     estudante = aluno(matricula_aluno= "", nome= "", cpf= "", email= "",)

     estudante.matrucula = input("informe a matricula: ").strip().capitalize()
     estudante.nome = input("Informe o nome do aluno: ").strip().title()
     estudante.cpf = input("Informe o CPF : ").title()
     estudante.email = input("inform o E-mail : ").strip
     
    

class professor:
    def __init__(self, matricula_professor, nome, email):
        self.matricula_professor = matricula_professor
        self.nome = nome
        self.email = email

class turma:
    def __init__(self, codigo_turma, turno, carga_horaria, numeros_alunos):
        self.codigo_turma = codigo_turma
        self.turno = turno
        self.carga_horaria = carga_horaria
        self.numeros_alunos = numeros_alunos

class curso:
    def __init__(self, id_curso, curso):
        self.id_curso = id_curso
        self.curso = curso
    
        
        
        
