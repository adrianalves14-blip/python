import sqlite3
import getpass

# Conexão com o banco de dados
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# Criação das tabelas
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    preco REAL NOT NULL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS vendas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER,
    produto_id INTEGER,
    quantidade INTEGER,
    total REAL,
    FOREIGN KEY(cliente_id) REFERENCES clientes(id),
    FOREIGN KEY(produto_id) REFERENCES produtos(id)
)
''')

conn.commit()

# Funções de cadastro e login
def cadastrar_usuario():
    username = input("Usuário: ")
    password = getpass.getpass("Senha: ")
    try:
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        print("Usuário cadastrado com sucesso!")
    except sqlite3.IntegrityError:
        print("Usuário já existe!")

def login():
    username = input("Usuário: ")
    password = getpass.getpass("Senha: ")
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = cursor.fetchone()
    if user:
        print(f"Bem-vindo {username}!")
        return True
    else:
        print("Usuário ou senha incorretos!")
        return False

# Funções de clientes
def cadastrar_cliente():
    nome = input("Nome do cliente: ")
    email = input("Email: ")
    cursor.execute("INSERT INTO clientes (nome, email) VALUES (?, ?)", (nome, email))
    conn.commit()
    print("Cliente cadastrado!")

def listar_clientes():
    cursor.execute("SELECT * FROM clientes")
    for cliente in cursor.fetchall():
        print(cliente)

# Funções de produtos
def cadastrar_produto():
    nome = input("Nome do produto: ")
    preco = float(input("Preço: "))
    cursor.execute("INSERT INTO produtos (nome, preco) VALUES (?, ?)", (nome, preco))
    conn.commit()
    print("Produto cadastrado!")

def listar_produtos():
    cursor.execute("SELECT * FROM produtos")
    for produto in cursor.fetchall():
        print(produto)

# Função de vendas
def registrar_venda():
    listar_clientes()
    cliente_id = int(input("ID do cliente: "))
    listar_produtos()
    produto_id = int(input("ID do produto: "))
    quantidade = int(input("Quantidade: "))
    
    cursor.execute("SELECT preco FROM produtos WHERE id=?", (produto_id,))
    preco = cursor.fetchone()[0]
    total = preco * quantidade
    
    cursor.execute("INSERT INTO vendas (cliente_id, produto_id, quantidade, total) VALUES (?, ?, ?, ?)",
                   (cliente_id, produto_id, quantidade, total))
    conn.commit()
    print(f"Venda registrada! Total: R${total:.2f}")

def listar_vendas():
    cursor.execute('''
        SELECT v.id, c.nome, p.nome, v.quantidade, v.total
        FROM vendas v
        JOIN clientes c ON v.cliente_id = c.id
        JOIN produtos p ON v.produto_id = p.id
    ''')
    for venda in cursor.fetchall():
        print(venda)

# Menu principal
def menu():
    while True:
        print("\n--- SISTEMA DE VENDAS ---")
        print("1. Cadastrar Cliente")
        print("2. Listar Clientes")
        print("3. Cadastrar Produto")
        print("4. Listar Produtos")
        print("5. Registrar Venda")
        print("6. Listar Vendas")
        print("7. Sair")
        escolha = input("Escolha: ")
        
        if escolha == "1":
            cadastrar_cliente()
        elif escolha == "2":
            listar_clientes()
        elif escolha == "3":
            cadastrar_produto()
        elif escolha == "4":
            listar_produtos()
        elif escolha == "5":
            registrar_venda()
        elif escolha == "6":
            listar_vendas()
        elif escolha == "7":
            break
        else:
            print("Opção inválida!")

# Execução do sistema
print("=== SISTEMA DE LOGIN ===")
while not login():
    print("Tente novamente ou cadastre um usuário.")
    opc = input("Deseja cadastrar um novo usuário? (s/n): ").lower()
    if opc == 's':
        cadastrar_usuario()

menu()
conn.close()