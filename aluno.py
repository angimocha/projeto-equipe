
alunos = []


def cadastrar_aluno():
    nome = input("Nome do aluno: ").strip()
    matricula = input("Matrícula: ").strip()

    for aluno in alunos:
        if aluno["matricula"] == matricula:
            print("Erro: já existe um aluno cadastrado com essa matrícula.")
            return

    aluno = {
        "nome": nome,
        "matricula": matricula
    }

    alunos.append(aluno)
    print("Aluno cadastrado com sucesso!")


def listar_alunos():
    if not alunos:
        print("Nenhum aluno cadastrado.")
        return

    print("\n--- ALUNOS CADASTRADOS ---")

    for aluno in alunos:
        print(f"Nome: {aluno['nome']}")
        print(f"Matrícula: {aluno['matricula']}")
        print("-------------------------")


def buscar_aluno():
    matricula = input("Digite a matrícula: ")

    for aluno in alunos:
        if aluno["matricula"] == matricula:
            print(f"Aluno encontrado: {aluno['nome']}")
            return

    print("Aluno não encontrado.")

def remover_aluno():
    matricula = input("Digite a matrícula do aluno que deseja remover: ")

    for aluno in alunos:
        if aluno["matricula"] == matricula:
            alunos.remove(aluno)
            print("Aluno removido com sucesso!")
            return

    print("Aluno não encontrado.")