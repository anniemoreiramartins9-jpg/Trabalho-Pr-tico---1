with open('tabuada_9.txt', 'w') as arquivo:
    arquivo.write("Tabuada de Multiplicação do 9\n")
    arquivo.write("-" * 30 + "\n")
    
  
    for i in range(1, 11):
        resultado = 9 * i
     
        arquivo.write(f"9 x {i} = {resultado}\n")

print("Arquivo 'tabuada_9.txt' gerado com sucesso!")