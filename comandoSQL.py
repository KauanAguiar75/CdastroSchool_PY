import mysql.connector

def conectar():
    conexao = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="#########",
    database="colegio_cadastro",
    autocommit=True
    )

    cursor = conexao.cursor()
    return conexao, cursor


# Tabela Cursos -->

#Adiciona dados a tabela C
def criar_cursos(i):
    conexao, cursor = conectar()
    comando = """ INSERT INTO Cursos (nome, duracao, preco) 
    values (%s,%s,%s) """
    cursor.execute(comando, i)
    conexao.commit

    cursor.close()
    conexao.close()


#criar_cursos(['Mysql', '200', 100.90])

#Verificação de tabela C
def ver_cursos():
    conexao, cursor = conectar()
    lista = []
    cursor.execute(""" Select * from cursos """)
    result = cursor.fetchall()

    for i in result:
        lista.append(i)
    return lista

    cursor.close()
    conexao.close()

#print(ver_cursos())

#Atualiza dados da tabela C
def update_cursos(i):
    conexao, cursor = conectar()
    comando = """ UPDATE cursos SET nome=%s, duracao=%s, preco=%s where id=%s"""
    cursor.execute(comando, i)
    conexao.commit

    cursor.close()
    conexao.close()

#N = ['POO', 220, 130.50, 1]
#update_cursos(N)

#Deleta dados da tabela C
def delete_cursos(i):
    conexao, cursor = conectar()
    comando = """ DELETE FROM cursos WHERE id=%s """
    cursor.execute(comando, (i,))
    conexao.commit

    cursor.close()
    conexao.close()

#delete_cursos([3])

#Tabela Turmas -->

#Adiciona dados a tabela T
def criar_turmas(i):
    conexao, cursor = conectar()
    comando = """ INSERT INTO turmas (nome, curso_id, data_inicio) 
    values (%s,%s,%s) """
    cursor.execute(comando, tuple(i))
    conexao.commit()

    cursor.close()
    conexao.close()

#criar_turmas(['Teste', '1', '2024-01-01'])

#Verificação de tabela T
def ver_turmas():
    conexao, cursor = conectar()
    lista = []
    cursor.execute(""" Select * from turmas """)
    result = cursor.fetchall()

    for i in result:
        lista.append(i)
    return lista

    cursor.close()
    conexao.close()



#print(ver_turmas())

#Atualiza dados da tabela T
def update_turmas(i):
    conexao, cursor = conectar()
    comando = """ UPDATE turmas SET nome=%s, curso_id=%s, data_inicio=%s where id_turma=%s"""
    cursor.execute(comando, i)
    conexao.commit

    cursor.close()
    conexao.close()

#N = ['Turma B', '1', '2025-10-13', 2]
#update_turmas(N)

#print(ver_turmas())

#Deleta dados da tabela T
def delete_turmas(i):
    conexao, cursor = conectar()
    comando = """ DELETE FROM turmas WHERE id_turma=%s """
    cursor.execute(comando, (i,))
    conexao.commit

    cursor.close()
    conexao.close()

#delete_turmas([3])

#Tabela Alunos -->

#Adiciona dados a tabela A
def criar_alunos(i):
    conexao, cursor = conectar()
    comando = """ INSERT INTO alunos (nome, email, telefone, data_nasc, sexo, cpf, turma_id) 
    values (%s,%s,%s,%s, %s,%s,%s) """
    cursor.execute(comando, i)
    conexao.commit()

    cursor.close()
    conexao.close()

#criar_alunos(['Teste', 'teste00@gmail.com', '11 00111-1100', '2000-01-01', 'M', '011-000-111-01', '1'])

#Verificação de tabela A
def ver_alunos():
    conexao, cursor = conectar()
    lista = []
    cursor.execute(""" Select * from alunos """)
    result = cursor.fetchall()

    for i in result:
        lista.append(i)
    return lista

    cursor.close()
    conexao.close()



#print(ver_alunos())

#Atualiza dados da tabela A
def update_alunos(i):
    conexao, cursor = conectar()
    comando = """ UPDATE alunos SET nome=%s, email=%s, telefone=%s, data_nasc=%s, sexo=%s, cpf=%s, turma_id=%s where id_aluno=%s"""
    cursor.execute(comando, i)
    conexao.commit()

    cursor.close()
    conexao.close()

#N = (['Lucia', 'lucia02@gmail.com', '55 9990287-6504', '2001-05-09', 'F', '067-668-427-08', '1', 2])
#update_alunos(N)

#print(ver_alunos())

#Deleta dados da tabela A
def delete_alunos(i):
    conexao, cursor = conectar()
    comando = """ DELETE FROM alunos WHERE id_aluno=%s """
    cursor.execute(comando, (i,))
    conexao.commit()

    cursor.close()
    conexao.close()

#delete_turmas([3])

def verificar_alunos(nome):
    conexao, cursor = conectar()
    comando = """ Select a.id_aluno,a.nome,a.email,a.telefone,a.data_nasc,a.sexo,a.cpf,
            t.nome from alunos a join turmas t on a.turma_id = t.id_turma
             where a.nome Like %s """
    cursor.execute(comando, (f"%{nome}%",))
    result = cursor.fetchall()


    cursor.close()
    conexao.close()

    return result

