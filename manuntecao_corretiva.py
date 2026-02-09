import json

def carregar_configuracao(caminho):
    with open(caminho, "r") as arquivo:
        config = json.load(arquivo)

    max_usuarios = config["usuarios_max"]  # possível KeyError
    modo_debug = config["debug"]  # KeyError
    lista_ids = config["ids"]  # pode ser None
    soma = 0
    for i in range(lista_ids):  # erro: iterável errado
        soma += i

    return max_usuarios, modo_debug, soma

usuarios, debug, total_ids = carregar_configuracao("config.json")
print(total_ids / usuarios)  # possível ZeroDivisionError




#CORREÇÃO#
import json

def carregar_configuracao(caminho):
    try:
        with open(caminho, "r") as arquivo:
            config = json.load(arquivo)
    except FileNotFoundError:
        raise Exception("Arquivo de configuração não encontrado")

    # validação de chaves
    max_usuarios = config.get("usuarios_max")
    modo_debug = config.get("debug", False)
    lista_ids = config.get("ids", [])

    if max_usuarios is None:
        raise Exception("usuarios_max é obrigatório")

    if not isinstance(lista_ids, list):
        raise Exception("ids deve ser uma lista de inteiros")

    soma = 0
    for i in lista_ids:
        if not isinstance(i, int):
            continue
        soma += i

    if max_usuarios == 0:
        return max_usuarios, modo_debug, soma

    return max_usuarios, modo_debug, soma

usuarios, debug, total_ids = carregar_configuracao("config.json")
if usuarios > 0:
    print(total_ids / usuarios)
else:
    print("Nenhum usuário configurado.")
