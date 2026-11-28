import os

def limpa_tela():
    os.system("cls")  

def main():
    print("Sistema inicializado com sucesso...")

    produto = {
        "codigo": 2031,
        "nome": "Camiseta",
        "preco": 29.99,
        "quantidade": 123,
        "categoria": "Vestuário"
    }

    print("Produto cadastrado com sucesso:")
    print(f"Código: {produto['codigo']}")
    print(f"Nome: {produto['nome']}")
    print(f"Preço: R${produto['preco']:.2f}")
    print(f"Quantidade: {produto['quantidade']}")
    print(f"Categoria: {produto['categoria']}")

limpa_tela()
main()