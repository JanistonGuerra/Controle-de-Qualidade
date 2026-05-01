pecas = []
caixa_atual = []
caixas = []

id_contador = 1


def validar_peca(peso, cor, comprimento):
    motivos = []

    if peso < 95 or peso > 105:
        motivos.append("Peso fora do padrão")

    if cor.lower() not in ["azul", "verde"]:
        motivos.append("Cor inválida")

    if comprimento < 10 or comprimento > 20:
        motivos.append("Comprimento fora do padrão")

    if len(motivos) == 0:
        return "aprovada", "OK"
    else:
        return "reprovada", ", ".join(motivos)


def cadastrar_peca():
    global id_contador

    try:
        peso = float(input("Digite o peso da peça: "))
        comprimento = float(input("Digite o comprimento da peça: "))
    except:
        print("Erro: digite valores numéricos válidos!")
        return

    cor = input("Digite a cor da peça: ").lower()

    status, motivo = validar_peca(peso, cor, comprimento)

    peca = {
        "id": id_contador,
        "peso": peso,
        "cor": cor,
        "comprimento": comprimento,
        "status": status,
        "motivo": motivo
    }

    pecas.append(peca)

    print(f"\nPeça {id_contador} cadastrada como {status.upper()}")

    # Lógica da caixa
    if status == "aprovada":
        caixa_atual.append(peca)

        if len(caixa_atual) == 10:
            caixas.append(caixa_atual.copy())
            caixa_atual.clear()
            print("📦 Caixa fechada com 10 peças!")

    id_contador += 1


def listar_pecas(tipo):
    if len(pecas) == 0:
        print("\nNenhuma peça cadastrada.")
        return

    encontrou = False

    for p in pecas:
        if p["status"] == tipo:
            print(f"\nID: {p['id']}")
            print(f"Peso: {p['peso']}")
            print(f"Cor: {p['cor']}")
            print(f"Comprimento: {p['comprimento']}")
            print(f"Status: {p['status']}")
            print(f"Motivo: {p['motivo']}")
            print("-" * 30)
            encontrou = True

    if not encontrou:
        print(f"\nNenhuma peça {tipo}.")


def remover_peca():
    if len(pecas) == 0:
        print("\nNenhuma peça para remover.")
        return

    try:
        id_remover = int(input("Digite o ID da peça para remover: "))
    except:
        print("Entrada inválida!")
        return

    for p in pecas:
        if p["id"] == id_remover:
            pecas.remove(p)
            print(f"Peça {id_remover} removida com sucesso!")
            return

    print("Peça não encontrada.")


def mostrar_caixas():
    if len(caixas) == 0:
        print("\nNenhuma caixa fechada ainda.")
        return

    for i, caixa in enumerate(caixas, start=1):
        print(f"\n📦 Caixa {i} ({len(caixa)} peças):")
        for p in caixa:
            print(f" - Peça ID {p['id']}")


def gerar_relatorio():
    if len(pecas) == 0:
        print("\nNenhuma peça cadastrada.")
        return

    total_aprovadas = 0
    total_reprovadas = 0

    motivos_contagem = {}

    for p in pecas:
        if p["status"] == "aprovada":
            total_aprovadas += 1
        else:
            total_reprovadas += 1

            motivos = p["motivo"].split(", ")

            for m in motivos:
                if m in motivos_contagem:
                    motivos_contagem[m] += 1
                else:
                    motivos_contagem[m] = 1

    print("\n===== RELATÓRIO FINAL =====")
    print(f"Total de peças: {len(pecas)}")
    print(f"Aprovadas: {total_aprovadas}")
    print(f"Reprovadas: {total_reprovadas}")

    print("\nMotivos de reprovação:")
    if len(motivos_contagem) == 0:
        print("Nenhuma reprovação registrada.")
    else:
        for motivo, qtd in motivos_contagem.items():
            print(f"- {motivo}: {qtd}")

    print(f"\nCaixas fechadas: {len(caixas)}")


def menu():
    while True:
        print("\n===== SISTEMA DE PRODUÇÃO =====")
        print("1 - Cadastrar nova peça")
        print("2 - Listar peças aprovadas")
        print("3 - Listar peças reprovadas")
        print("4 - Remover peça")
        print("5 - Listar caixas fechadas")
        print("6 - Gerar relatório")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_peca()

        elif opcao == "2":
            listar_pecas("aprovada")

        elif opcao == "3":
            listar_pecas("reprovada")

        elif opcao == "4":
            remover_peca()

        elif opcao == "5":
            mostrar_caixas()

        elif opcao == "6":
            gerar_relatorio()

        elif opcao == "0":
            print("Encerrando o sistema...")
            break

        else:
            print("Opção inválida!")


menu()