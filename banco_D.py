import mysql.connector

#Base
conexao = mysql.connector.connect(
    host ='127.0.0.1',
    user ='root',
    password='#######',
    database ='colegio_cadastro'
)

cursor = conexao.cursor()

#Cria tabela cursos
try:
    cursor.execute(""" CREATE TABLE IF NOT EXISTS cursos(
        id int primary key auto_increment,
        nome varchar(255) not null,
        duracao int,
        preco decimal(10,2)            
    )""")
    conexao.commit()
    print("tabela cursos criada com sucesso")
except Exception as e:
    print("Erro ao criar a tabela.")
    print(e)

# Cria tabela turmas
try:
    cursor.execute(""" CREATE TABLE IF NOT EXISTS turmas(
        id_turma int primary key auto_increment,
        nome varchar(255) not null,
        curso_id int,
        data_inicio date,
        foreign key (curso_id) references cursos (id) 
                on update cascade 
                on delete cascade  
    )""")
    conexao.commit()
    print("tabela turmas criada com sucesso")
except Exception as e:
    print("Erro ao criar a tabela.")
    print(e)

#Cria a tabela alunos
try:
    cursor.execute(""" CREATE TABLE IF NOT EXISTS alunos(
        id_aluno int primary key auto_increment,
        nome varchar(255) not null,
        email varchar(200),
        telefone varchar(20),
        data_nasc date,
        sexo enum('M', 'F'),
        cpf varchar(20),
        turma_id int,
        foreign key (turma_id) references turmas (id_turma)
                on delete cascade          
    )""")
    conexao.commit()
    print("tabela alunos criada com sucesso")
except Exception as e:
    print("Erro ao criar a tabela.")
    print(e)

cursor.close()
conexao.close()