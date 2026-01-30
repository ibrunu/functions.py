lista_numeros = [1,2,3,4,5,6,7,8,9,10]
#                0                  9
print(lista_numeros)
lista_numeros[0]
lista_numeros.append(11)
lista_numeros.insert(1,0)
lista_numeros.index(10)


for x in lista_numeros:
    print(x)
    
for x in range(len(lista_numeros)):
    print(x)

estoque = {
    'sabonete': 10,
    'shampoo' : 25,
    'hidratante' : 15
        
}
estoque.update({'sabonete': 15, 'condicionador': 15})
print(estoque)


#desafio em python
produtos = []
carrinho = []
def cadastrar_produto():
    id_produto = len(produtos) + 1
    nome = input("Nome do produto: ")
    preco = float(input("Preço do produto: "))
    categoria = input("Categoria do produto: ")
    produto = {
        "id": id_produto,
        "nome": nome,
        "preco": preco,
        "categoria": categoria
    }
produtos.append(produtos)
print(f"Produto cadastrado!\n")
def listar_produtos():
    
    def menu():
    while True:
        print("Sistema de Pedidos")
        print("1. Cadastrar produto")
        print("2. Listar produtos")
        print("3. Adicionar ao carrinho")
        print("4. Mostrar resumo do pedido")
        print("5. Sair")
        escolha = input("Escolha opção: ")
        