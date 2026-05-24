#SISTEMA DE CONTROLE DE RETRABALHO - EMBUTIDOS

#CAPTURA A DATA ATUAL AUTOMATICAMENTE E PERMITE ADICIONAR DIAS AS DATAS
from datetime import datetime, timedelta

# ESTRUTURAS DE DADOS
estoque = []
historico_descarte = []

ultimo_lote = 0

motivos_validos = [
    "BOLOR",
    "FORA PADRAO",
    "SEM COR",
    "DESCARTE"
]

# FUNÇÃO: GERAÇÃO DE LOTE 
def gerar_lote():
    global ultimo_lote
    ultimo_lote += 1
    return str(ultimo_lote).zfill(3)

# FUNÇÃO: APONTAR RETRABALHO 
def apontar_retrabalho():

    produto = input("DIGITE O CÓDIGO DO PRODUTO: ").strip()

    try:
        quantidade = int(input("DIGITE A QUANTIDADE: "))
    except ValueError:
        print(" Quantidade inválida.")
        return

    print("\nMOTIVOS DISPONÍVEIS:")
    for motivo in motivos_validos:
        print(f"- {motivo}")

    motivo = input("\nDIGITE O MOTIVO: ").strip().upper()

    if motivo not in motivos_validos:
        print(" Motivo inválido.")
        return

    # DATAS AUTOMÁTICAS
    data_fabricacao = datetime.now().date()
    data_validade = data_fabricacao + timedelta(days=30)

    # GERAÇÃO AUTOMATICA DO LOTE
    lote = gerar_lote()

    # CRIAR RASTREABILIDADE 
    registro = {
        "produto": produto,
        "lote": lote,
        "quantidade": quantidade,
        "motivo": motivo,
        "fabricacao": data_fabricacao,
        "validade": data_validade
    }
    # SE FOR DESCARTE
    if motivo == "DESCARTE":
        # SALVA HISTÓRICO DO LOTE ORIGINAL
        historico_descarte.append(registro.copy())
        # ENVIA PARA LOTE RET
        lote_ret = next(
            (
                item for item in estoque
                if item["produto"] == produto and item["lote"] == "RET"
            ),
            None
        )

        if lote_ret:
            lote_ret["quantidade"] += quantidade
        else:
            estoque.append({
                "produto": produto,
                "lote": "RET",
                "quantidade": quantidade,
                "motivo": "DESCARTE",
                "fabricacao": data_fabricacao,
                "validade": data_validade
            })

        print("DESCARTE REGISTRADO COM SUCESSO")
        print(f"Lote original gerado: {lote}")
        print("Lote transferido automaticamente para RET")

    # SE FOR QUALQUER OUTRO MENOS DESCARTE 
    else:

        estoque.append(registro)

        print("RETRABALHO REGISTRADO COM SUCESSO")
        print(f"Produto: {produto}")
        print(f"Lote: {lote}")
        print(f"Motivo: {motivo}")
# FUNÇÃO: MOSTRAR ESTOQUE =
def mostrar_estoque():

    print("\n===================================")
    print("         ESTOQUE ATUAL")
    print("===================================")

    if not estoque:
        print("Nenhum item em estoque.")
        return

    for item in estoque:

        print(f"""
Produto: {item['produto']}
Lote: {item['lote']}
Quantidade: {item['quantidade']}
Motivo: {item['motivo']}
Fabricação: {item['fabricacao']}
Validade: {item['validade']}
-----------------------------------
""")

# FUNÇÃO: HISTÓRICO DE DESCARTE 
def mostrar_historico_descarte():

    print("\n===================================")
    print("     HISTÓRICO DE DESCARTE")
    print("===================================")

    if not historico_descarte:
        print("Nenhum descarte registrado.")
        return

    for item in historico_descarte:

        print(f"""
Produto: {item['produto']}
Lote Original: {item['lote']}
Quantidade: {item['quantidade']}
Motivo: {item['motivo']}
Fabricação: {item['fabricacao']}
Validade: {item['validade']}
-----------------------------------
""")

# FUNÇÃO: RELATÓRIO POR MOTIVO 
def relatorio_por_motivo():

    print("\n===================================")
    print("      RELATÓRIO POR MOTIVO")
    print("===================================")

    contador = {}

    for item in estoque:

        motivo = item["motivo"]

        if motivo not in contador:
            contador[motivo] = item["quantidade"]
        else:
            contador[motivo] += item["quantidade"]

    if not contador:
        print("Nenhum dado disponível.")
        return

    for motivo, total in contador.items():
        print(f"{motivo}: {total} unidades")

# MENU PRINCIPAL
while True:

    print("\n=====================================")
    print(" SISTEMA DE RETRABALHO - EMBUTIDOS")
    print("=====================================")
    print("1 - Apontar retrabalho")
    print("2 - Mostrar estoque")
    print("3 - Histórico de descarte")
    print("4 - Relatório por motivo")
    print("5 - Encerrar sistema")
    print("=====================================")

    opcao = input("ESCOLHA UMA OPÇÃO: ").strip()

    if opcao == "1":
        apontar_retrabalho()

    elif opcao == "2":
        mostrar_estoque()

    elif opcao == "3":
        mostrar_historico_descarte()

    elif opcao == "4":
        relatorio_por_motivo()

    elif opcao == "5":
        print(" Encerrando sistema...")
        break

    else:
        print("Opção inválida.")