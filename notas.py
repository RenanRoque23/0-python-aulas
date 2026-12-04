nota_1 = float(input("Nota 1:"))
nota_2 = float(input("Nota 2:"))
nota_3 = float(input("Nota 3:"))

nota = (nota_1 + nota_2 + nota_3)/3

if nota == 10:
    print(f"media: {nota}, notas perfeitas, aprovado")
elif nota >= 5:
    print(f"media: {nota}, aprovado")
else:
    print(f"media: {nota}, reprovado")
