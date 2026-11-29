# Matheus Augusto Muller Calazans - RA 129678

def le_arquivo(filename: str) -> str:
    f = open(filename)
    texto = f.read()
    f.close()
    return texto


def contar_palavras(texto: str) -> dict[str, int]:
    ocorrencias: dict[str, int] = {}
    for palavra in texto.split():
        if palavra in ocorrencias:
            ocorrencias[palavra] += 1
        else:
            ocorrencias[palavra] = 1
    return ocorrencias


def main() -> None:
    nome_arquivo = input("Digite o nome do arquivo de texto: ").strip()
    try:
        texto = le_arquivo(nome_arquivo)
    except FileNotFoundError:
        print(f"Erro: arquivo '{nome_arquivo}' não encontrado.")
        return

    ocorrencias = contar_palavras(texto)
    print(f"Arquivo carregado. Total de palavras diferentes: {len(ocorrencias)}")

    while True:
        consulta = input("\nDigite a palavra para consultar (ou '0' para sair): ").strip()
        if consulta == "0":
            print("Programa encerrado.")
            break
        if not consulta:
            continue

        if consulta in ocorrencias:
            print(f"A palavra '{consulta}' aparece {ocorrencias[consulta]} vez(es) no texto.")
        else:
            print(f"A palavra '{consulta}' aparece 0 vez(es) no texto.")


if __name__ == "__main__":
    main()