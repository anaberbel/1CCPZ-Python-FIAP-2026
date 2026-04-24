#recebe duas notas de 0 a 10 e calcule a media aritmetica
from jinja2.lexer import float_re
def valida_nota(nota):
    while nota < 0 or nota > 10:
        print(f"Valor inválido! A nota deve estar entre 0 e 10")
        nota = float(input("Digite a nota novamente: "))
    return nota

notaA = float(input("Digite a primeira nota: "))
notaA = valida_nota(notaA)

notaB = float(input("Digite a segunda nota: "))
notaB = valida_nota(notaB)

media= (notaA + notaB) / 2
print(media)


