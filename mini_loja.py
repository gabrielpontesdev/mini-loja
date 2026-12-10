estoque = [
    {"produto": "mouse", "preco": 50.0, "quantidade": 10},
    {"produto": "teclado", "preco": 120.0, "quantidade": 0},
    {"produto": "monitor", "preco": 800.0, "quantidade": 3},
    {"produto": "cabo hdmi", "preco": 25.0, "quantidade": 15},
    {"produto": "webcam", "preco": 200.0, "quantidade": 0},
]

def buscar (estoque, produto):
    for item in estoque:
        if item["produto"] == produto:
            return item
    return None

input_produto = input("Digite o nome do produto que deseja buscar: ")
input_produto = input_produto.strip().lower()

produto = buscar(estoque, input_produto)
if produto is None:
    print("Produto não encontrado")
else:
    try:
        input_quantidade = int(input("Digite a quantidade desejada: "))

        if input_quantidade <= 0:
            print("Quantidade inválida")
        elif produto["quantidade"] < input_quantidade:
            print("Estoque insuficiente")
        else:
            produto["quantidade"] -= input_quantidade
            total_preco = produto["preco"] * input_quantidade

            print(f"Compra aprovada: {input_quantidade}x {produto['produto'].title()} = R${total_preco:.2f}")
            print(f"Estoque restante de {produto['produto'].title()}: {produto['quantidade']}")
    except ValueError:
        print("Quantidade inválida")