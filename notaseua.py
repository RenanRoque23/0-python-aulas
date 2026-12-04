nota_1 = float(input("Nota 1:"))
nota_2 = float(input("Nota 2:"))
nota_3 = float(input("Nota 3:"))

nota = round((nota_1 + nota_2 + nota_3)/3, 2)



if nota == 10:
    print(f"media: {nota}, notas perfeitas, aprovado, USA:A")
elif nota >= 9:
    print(f"media: {nota}, aprovado, USA:A")
elif nota >= 8:
    print(f"media: {nota}, aprovado, USA:B")
elif nota >= 7:
    print(f"media: {nota}, aprovado, USA:C")
elif nota >= 6:
    print(f"media: {nota}, aprovado, USA:D")
elif nota >= 5:
    print(f"media: {nota}, aprovado, USA:F")
else:
    print(f"media: {nota}, reprovado, USA:F")
"""A (9 a 10)
B (8 a 8.9)
C (7 a 7.9)
D (6 a 6.9)
F (Menor que 6)"""