print(f"Calculadora de valor de carga\n")

state = int(input(f"1 - São Paulo\n"
                  "2 - Rio de Janeiro\n"
                  "3 - Minas Gerais\n"
                  "4 - Espírito Santo\n"
                  "5 - Goiás\n\n"
                  "Insira o número que corresponde ao estado de origem do caminhão: "))

load_weight = float(input(f"\nInsira o peso da carga, em toneladas: "))
load_code = int(input(f"\nInsira o código da carga: "))
converted_weight = load_weight * 1000

def calculate_weight_price(converted_weight, load_code):
    weight_price = 0
    if load_code <= 20:
        weight_price = converted_weight * 100
    elif load_code <= 30:
        weight_price = converted_weight * 250
    else:
        weight_price = converted_weight * 340
    return weight_price

def calculate_tax(weight_price,state):
    if state == 1:
        tax = 0.35 * weight_price
    elif state == 2:
        tax = 0.25 * weight_price
    elif state == 3:
        tax = 0.15 * weight_price
    elif state == 4:
        tax = 0.05 * weight_price
    else:
        tax = 0.0
    return tax

weight_price = calculate_weight_price(converted_weight,load_code)
tax = calculate_tax(weight_price,state)
total_price = weight_price + tax


print(f"\nValor da carga: R$ {weight_price:.2f}")
print(f"Imposto: R$ {tax:.2f}")
print(f"Valor total: R$ {total_price:.2f}")
