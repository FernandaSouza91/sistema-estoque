# Sistema CRUD ,Criar um produto, ler os produtos do estoque, atualizar a lista  e deletar.

import sqlite3
DB_NAME = 'estoque.db'

def conectar():
    return sqlite3.connect(DB_NAME)


def criar_tabelas():
    conn = conectar()
    cursor = conn.cursor()
    """Executa os comandos DDL para criar as tabelas """
    print('\n--- 1. Criação das Tabelas (DDL) ---')

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Estoque (
        IDestoque INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        descricao TEXT NOT NULL,
        preco REAL NOT NULL,
        quantidade INTEGER NOT NULL,
        valor REAL NOT NULL
    );
    """)
    conn.commit()
    conn.close()


def inserir_produto(nome,descricao, preco, quantidade):
    valor = preco * quantidade
    conn = conectar()
    cursor = conn.cursor()
    


    cursor.execute("""
        INSERT INTO Estoque (nome, descricao, preco, quantidade, valor)
        VALUES (?, ?, ?,?, ?)
    """, (nome, descricao, preco, quantidade,valor))

    conn.commit()
    print("✅ Produto cadastrado!")
    conn.close()

def listar_produtos():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Estoque")
    dados = cursor.fetchall()

    conn.close()
    return dados

def atualizar_produto(id_produto, nome, descricao, preco, quantidade):
    valor = preco * quantidade

    conn = conectar()
    cursor = conn.cursor()
   


    cursor.execute("""
        UPDATE Estoque
        SET nome = ?, descricao = ?, preco = ?, quantidade = ?, valor = ?
        WHERE IDestoque = ?
    """, (nome, descricao, preco, quantidade, valor, id_produto))

    conn.commit()
    print("✅ Produto atualizado!")
    conn.close()
 
def remover_produto(id_produto):
    conn = conectar()
    cursor = conn.cursor()
    


    cursor.execute(
        "DELETE FROM Estoque WHERE IDestoque = ?",
        (id_produto,)
    )

    conn.commit()
    print("✅ Produto removido!")
    conn.close()

def menu():
    print("\n--- SISTEMA ESTOQUE ---")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Atualizar produto")
    print("4 - Remover produto")
    print("5 - Sair")

def cadastrar_terminal():
    nome = input("Nome: ")
    descricao = input("Descrição: ")
    preco = float(input("Preço: "))
    quantidade = int(input("Quantidade: "))

    inserir_produto(nome, descricao, preco, quantidade)

def sistema(): 
    
    while True:
        menu()
        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar_terminal()

        elif opcao == "2":
            produtos = listar_produtos()

            print("\n--- PRODUTOS ---")
            print("ID | Nome | Descrição | Preço | Qtd | Valor")
            for p in produtos:
                print(p)

        elif opcao == "3":
            idp = int(input("ID: "))
            nome = input("Nome: ")
            desc = input("Descrição: ")
            preco = float(input("Preço: "))
            qtd = int(input("Quantidade: "))

            atualizar_produto(idp, nome, desc, preco, qtd)

        elif opcao == "4":
            idp = int(input("ID: "))
            remover_produto(idp)

        elif opcao == "5":
            print("Encerrando sistema...")
            break

        else:
            print("❌ Opção inválida")



if __name__ == "__main__":
    criar_tabelas()
    print("✅ Banco pronto!")
    sistema()


  