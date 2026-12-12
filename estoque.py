import sqlite3  # traz o banco de dados para o python
# cria o banco de dados da natisec
conexao = sqlite3.connect('estoque.loja_natisec.db')
cursor = conexao.cursor()  # cursor executa os comandos no banco de dados
cursor.execute("""
  create table if not exists produtos(
    id integer primary key,
    nome text,
    quantidade integer
    )
  """)
cursor.execute("DELETE FROM produtos")
cursor.execute(
    "INSERT INTO produtos (id, nome, quantidade) values (1, 'iphone', 1)")
conexao.commit()


def vender(cliente):
    cursor.execute(
        "update produtos set quantidade = quantidade - 1 where id = 1 AND quantidade > 0")
    conexao.commit()
    if cursor.rowcount == 1:
        print(cliente, "compra confirmada,! o iphone é seu")
    else:
        print("Desculpe,", cliente, "o iphone está esgotado")


print("Bem-vindo a loja Natisec, temos apenas 1 iphone em estoque")
vender("joão")
vender("fernando")
conexao.close()
