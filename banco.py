import sqlite3

#Conexão com o banco
banco = sqlite3.connect("escola.db")
cursor = banco.cursor()

# 1 - CREATE: Criação das tabelas
cursor.execute("""
CREATE TABLE IF NOT EXISTS alunos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    idade INTEGER,
    email TEXT
)
""")




#cursor.execute("INSERT INTO alunos (nome,idade,email) VALUES (?,?,?)",("Eduarda",16,"Eduarda@01"))
#cursor.execute("INSERT INTO alunos (nome,idade,email) VALUES (?,?,?)",("Lorrani",16,"Loloh@23"))
#cursor.execute("INSERT INTO alunos (nome,idade,email) VALUES (?,?,?)",("Beatriz",16,"Bibia@43"))
#cursor.execute("SELECT * FROM alunos WHERE id = 1")
#print(cursor.fetchall())
cursor.execute("UPDATE alunos SET nome = 'Samira' WHERE nome = 'Eduarda' ")
#cursor.execute("DELETE FROM alunos where id = 3 ")




banco.commit()
