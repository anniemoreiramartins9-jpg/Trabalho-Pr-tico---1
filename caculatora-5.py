
nome_aluno = input("Digite o nome do aluno: ")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))


media = (nota1 + nota2) / 2

if media >= 6:
    situacao = "Aprovado"
else:
    situacao = "Reprovado"


with open('resultado_aluno.txt', 'w', encoding='utf-8') as arquivo:
    arquivo.write(f"Aluno: {nome_aluno}\n")
    arquivo.write(f"Média Final: {media:.2f}\n")
    arquivo.write(f"Situação: {situacao}\n")

print(f"\nResultado de {nome_aluno} processado e salvo com sucesso!")