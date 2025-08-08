import sqlite3
Db_file = r"C:\Users\sustu\OneDrive\Pictures\Programação\Python\Login e Register\banco.db"

with sqlite3.connect(Db_file,check_same_thread=False) as connection:

    cursor = connection.cursor()

    # Criar a Table - Create
    cursor.execute("""CREATE TABLE IF NOT EXISTS Pessoas
    (id INTEGER  primary key AUTOINCREMENT, 
    nome text, 
    CPF text,
    img blob,
    senha text,
    gmail text,
    Telefone text)""")

    # cursor.execute("DROP TABLE Pessoas")

    # Adicionar os itens - INSERT 
    def Add(nome,cpf,img,senha,gmail,Telefone):
        cursor.execute(f""" 
        INSERT INTO Pessoas values (NULL,'{nome}','{cpf}','{img}','{senha}','{gmail}','{Telefone}')
        """)
        connection.commit()

    def select_all():
        select = cursor.execute("SELECT * FROM Pessoas")

        return select.fetchall()

    connection.commit()