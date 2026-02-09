# 📦 Sistema de Controle de Estoque (CRUD em Python)

Este projeto é um sistema simples de controle de estoque desenvolvido em Python, utilizando SQLite como banco de dados.

O sistema permite realizar operações básicas de CRUD:

- ✅ Criar (Cadastrar produtos)
- 📄 Ler (Listar produtos)
- ✏️ Atualizar (Editar produtos)
- ❌ Deletar (Remover produtos)

---

## 🚀 Funcionalidades

- Cadastro de produtos com:
  - Nome
  - Descrição
  - Preço
  - Quantidade
- Cálculo automático do valor total
- Listagem completa dos produtos
- Atualização de informações
- Remoção por ID
- Armazenamento em banco SQLite

---

## 🛠️ Tecnologias Utilizadas

- Python 3  
- SQLite3 (Banco de dados embutido)

---

## 📁 Estrutura do Projeto

sistema-estoque/

├──sistema_de_estoque.py
└── README.md


---

## ▶️ Como Executar o Projeto

### 1️⃣ Clone o repositório

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
2️⃣ Acesse a pasta do projeto
cd sistema-estoque
3️⃣ Execute o programa
python sistema_de_estoque.py
ou

python3 sistema_de_estoque.py
💻 Como Usar o Sistema
Ao executar o programa, será exibido o seguinte menu:

--- SISTEMA ESTOQUE ---
1 - Cadastrar produto
2 - Listar produtos
3 - Atualizar produto
4 - Remover produto
5 - Sair
📌 Exemplo de Uso
1️⃣ Cadastrar produto
Informe nome, descrição, preço e quantidade.

2️⃣ Listar produtos
Exibe todos os produtos cadastrados.

3️⃣ Atualizar produto
Informe o ID do produto e os novos dados.

4️⃣ Remover produto
Informe o ID do produto para exclusão.

📊 Estrutura do Banco de Dados
Tabela: Estoque

Campo	Tipo	Descrição
IDestoque	INTEGER	Chave primária
nome	TEXT	Nome do produto
descricao	TEXT	Descrição do produto
preco	REAL	Preço unitário
quantidade	INTEGER	Quantidade em estoque
valor	REAL	Preço total (Qtd × Preço)
🎯 Objetivo do Projeto
Este projeto foi desenvolvido com fins educacionais para praticar:

Programação em Python

Banco de dados SQLite

Operações CRUD

Sistemas em modo terminal

Organização de projetos

👩‍💻 Autora
Fernanda Souza da Silva
Estudante de Análise e Desenvolvimento de Sistemas