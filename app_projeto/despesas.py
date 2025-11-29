
despesas = [] 

def adicionar_despesa():
    print("\n--- Adicionar despesa ---")
    data = input("Data (AAAA-MM-DD): ")
    categoria = input("Categoria: ")
    valor = float(input("Valor (R$): "))
    descricao = input("Descrição: ")

    despesa = {
        "data": data,
        "categoria": categoria,
        "valor": valor,
        "descricao": descricao
    }

    despesas.append(despesa)
    print("Despesa adicionada!\n")


def listar_despesas():
    print("\n--- Todas as despesas ---")
    if not despesas:
        print("Nenhuma despesa cadastrada.\n")
        return

    total = 0
    for d in despesas:
        print(f"{d['data']} | {d['categoria']} | R$ {d['valor']} | {d['descricao']}")
        total += d["valor"]

    print(f"Total gasto: R$ {total}\n")


def total_por_categoria():
    print("\n--- Total por categoria ---")
    if not despesas:
        print("Nenhuma despesa cadastrada.\n")
        return

    categorias = {}

    for d in despesas:
        cat = d["categoria"]
        categorias[cat] = categorias.get(cat, 0) + d["valor"]

    for cat, val in categorias.items():
        print(f"{cat}: R$ {val}")

    print("")


def maior_categoria():
    print("\n--- Categoria com maior gasto ---")
    if not despesas:
        print("Nenhuma despesa cadastrada.\n")
        return

    categorias = {}

    for d in despesas:
        cat = d["categoria"]
        categorias[cat] = categorias.get(cat, 0) + d["valor"]

    maior = max(categorias, key=categorias.get)
    print(f"A maior categoria é: {maior} (R$ {categorias[maior]})\n")


def menu():
    while True:
        print("===== MENU =====")
        print("1 - Adicionar despesa")
        print("2 - Listar despesas")
        print("3 - Total por categoria")
        print("4 - Categoria com maior gasto")
        print("5 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            adicionar_despesa()
        elif opcao == "2":
            listar_despesas()
        elif opcao == "3":
            total_por_categoria()
        elif opcao == "4":
            maior_categoria()
        elif opcao == "5":
            print("Saindo...")
            break
        else:
            print("Opção inválida!\n")
