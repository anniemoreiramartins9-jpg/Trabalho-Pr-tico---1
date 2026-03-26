
try:
    with open('dados_pessoa.txt', 'r', encoding='utf-8') as arquivo:
      
        lista_de_linhas = arquivo.readlines()

    print("Conteúdo do arquivo convertido em lista:")
    print(lista_de_linhas)

   
    lista_limpa = [linha.strip() for linha in lista_de_linhas]
    print("\nLista formatada (sem o \\n):")
    print(lista_limpa)

except FileNotFoundError:
    print("Erro: O arquivo 'dados_pessoa.txt' não foi encontrado. Execute o exercício 2 primeiro!")