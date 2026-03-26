from datetime import date

nome = input("Digite o nome completo: ")
rg = input("Digite o RG: ")
cpf = input("Digite o CPF: ")
ano_nascimento = int(input("Digite o ano de nascimento (ex: 1995): "))


ano_atual = date.today().year
idade = ano_atual - ano_nascimento


with open('dados_pessoa.txt', 'w', encoding='utf-8') as arquivo:
    arquivo.write(f"--- Ficha de Cadastro ---\n")
    arquivo.write(f"Nome: {nome}\n")
    arquivo.write(f"RG: {rg}\n")
    arquivo.write(f"CPF: {cpf}\n")
    arquivo.write(f"Ano de Nascimento: {ano_nascimento}\n")
    arquivo.write(f"Idade: {idade} anos\n")

print("\nProcesso concluído! Os dados foram guardados em 'dados_pessoa.txt'.")