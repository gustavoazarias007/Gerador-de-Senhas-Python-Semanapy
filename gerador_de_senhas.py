import secrets
import string


def gerar_senha_aleatoria(tamanho=12):
    
    caracteres = string.ascii_letters + string.digits + string.punctuation
    senha = "".join(secrets.choice(caracteres) for _ in range(tamanho))
    return senha


def avaliar_forca_senha(senha):

    tem_maiuscula = any(c.isupper() for c in senha)
    tem_minuscula = any(c.islower() for c in senha)
    tem_numero = any(c.isdigit() for c in senha)
    tem_simbolo = any(c in string.punctuation for c in senha)

    criterios_atendidos = sum(
        [tem_maiuscula, tem_minuscula, tem_numero, tem_simbolo]
    )

    if len(senha) < 6:
        return "Fraca (muito curta)"
    elif criterios_atendidos <= 2:
        return "Fraca"
    elif criterios_atendidos == 3:
        return "Média"
    else:
        return "Forte"


def criar_senha_manual():

    while True:
        senha = input("\nDigite a senha desejada (mínimo 6 caracteres): ")

        if len(senha) < 6:
            print("Atenção: A senha precisa ter pelo menos 6 caracteres.")
            continue

        forca = avaliar_forca_senha(senha)
        print(f"Força da sua senha: {forca}")

        confirmar = (
            input("Deseja confirmar e usar essa senha? (s/n): ").strip().lower()
        )
        if confirmar in ("s", "sim"):
            return senha
        else:
            print("Certo, vamos tentar criar outra.")


def menu():

    print("=== Sistema Gerador de Senhas ===")

    while True:
        print("\nO que você deseja fazer?")
        print("1 - Gerar uma senha aleatória")
        print("2 - Criar minha própria senha")
        print("3 - Sair")

        opcao = input("Escolha uma opção (1/2/3): ").strip()

        if opcao == "1":
            try:
                tamanho = int(
                    input("Digite o tamanho da senha (recomendado: 12): ")
                )
                if tamanho < 4:
                    print("Tamanho muito curto. Ajustando para o mínimo de 4.")
                    tamanho = 4

                senha = gerar_senha_aleatoria(tamanho)
                print(f"\nSenha gerada: {senha}")
                print(f"Nível de segurança: {avaliar_forca_senha(senha)}")

            except ValueError:
                print("Erro: Por favor, digite apenas números inteiros.")

        elif opcao == "2":
            senha = criar_senha_manual()
            print(f"\nSenha personalizada definida com sucesso: {senha}")

        elif opcao == "3":
            print("Saindo do sistema. Mantenha suas senhas seguras!")
            break

        else:
            print("Opção inválida! Tente novamente escolhendo 1, 2 ou 3.")


# Ponto de entrada padrão em scripts Python
if __name__ == "__main__":
    menu()