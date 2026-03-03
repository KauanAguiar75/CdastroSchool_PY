from tkinter.ttk import *
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter import filedialog as fd
from PIL import ImageTk, Image
from tkcalendar import Calendar, DateEntry
from datetime import datetime
import comandoSQL

#cores
co1 = '#000000'
co2 = "#FFFFFF"
co3 = '#00BFFF'
co4 = '#2ecc71'
co5 = '#FF0000'
co6 = '#4169E1'
co7 = "#f1c40f"


# Tela
janela = Tk()
janela.title("")
janela.geometry('850x620')
janela.configure(background=co2)
janela.resizable(width=FALSE, height=FALSE)
janela.grid_rowconfigure(5, weight=1)
janela.grid_columnconfigure(0, weight=1)


estilo = Style(janela)
estilo.theme_use("clam")

# Frames

# LOGO
frame_logo = Frame(janela, width=850, height=56, bg=co3)
frame_logo.grid(row=0, column=0, sticky=EW)
app_lg = Image.open(r'C:\Users\ka001\Documents\Python\SQL_PY\CdastroSchool_PY\img\logo.png')
app_lg = app_lg.resize((50,50))
app_lg = ImageTk.PhotoImage(app_lg)
app_logo = Label(frame_logo, image=app_lg, text="cadastro de alunos", width=850, compound=LEFT, relief=RAISED, anchor=NW, font='Ivy 15 bold', bg=co3, fg=co2)
app_logo.image = app_lg
app_logo.place(x=0, y=0)

ttk.Separator(janela, orient=HORIZONTAL).grid(row=1, columnspan=1, ipadx=680)

#Frame e botão Cadastro
frame_dados = Frame(janela, width=850, height=80, bg=co2)
frame_dados.grid(row=2, column=0, sticky=NSEW)
buttom_image = Image.open(r'C:\Users\ka001\Documents\Python\SQL_PY\CdastroSchool_PY\img\plus.png')
buttom_image = buttom_image.resize((18,18))
buttom_image = ImageTk.PhotoImage(buttom_image)
buttom_cadastro = Button(frame_dados, command=lambda:control('cadastro'), image=buttom_image, text="Cadastro", width=100, compound=LEFT, overrelief=RIDGE,  font='Ivy 11', bg=co2, fg=co1)
buttom_cadastro.image = buttom_image
buttom_cadastro.place(x=10, y=50)

ttk.Separator(janela, orient=HORIZONTAL).grid(row=3, columnspan=1, ipadx=680, sticky=EW)

#Frame e botão Adicionar
frame_insert = Frame(janela, width=850, height=230, bg=co6)
frame_insert.grid(row=4, column=0, sticky=NSEW)
buttom_image_ad = Image.open(r'C:\Users\ka001\Documents\Python\SQL_PY\CdastroSchool_PY\img\plus.png')
buttom_image_ad = buttom_image_ad.resize((18,18))
buttom_image_ad = ImageTk.PhotoImage(buttom_image_ad)
buttom_adicionar = Button(frame_dados, command=lambda:control('adicionar'), image=buttom_image_ad, text="Adicionar", width=100, compound=LEFT, overrelief=RIDGE,  font='Ivy 11', bg=co2, fg=co1)
buttom_adicionar.image = buttom_image_ad
buttom_adicionar.place(x= 130, y=50)

frame_tabela = Frame(janela, width=850, height=200, bg=co2)
frame_tabela.grid(row=5, column=0, sticky=NSEW, padx=5, pady=5)
frame_tabela.grid_columnconfigure(0, weight=1)
frame_tabela.grid_rowconfigure(1, weight=1)



#Funções -->

def criar_botao(frame, texto, cor, x, y, comando=None):
    botao = Button(frame,text=texto, width=9,height=1,font=('Ivy 8 bold'), bg=cor, fg=co1, relief=FLAT, overrelief=RIDGE, command=comando)
    botao.place(x=x, y=y)
    return botao


def alunos():
    #Criando a janela de cadastro de Alunos

    def novo_aluno():
        nome = a_nome.get()
        email = a_email.get()
        telefone = a_telefone.get()
        data = data_nascimento.get()
        sexo = a_sexo.get()
        cpf = a_cpf.get()
        turma = a_turma.get()

        turma_id = mapa_turmas[turma]

        try:
            data = datetime.strptime(data, "%m/%d/%y").strftime("%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Erro", "Data invalida")
            return

        lista = [nome, email, telefone, data, sexo, cpf, turma_id]

        #Verificação de Preenchimento
        for i in lista:
            if i =="":
                messagebox.showerror('Erro', 'Preencha todos os campos!')
                return
            
        #Inserindo os Dados
        
        comandoSQL.criar_alunos(lista)

        messagebox.showinfo('Sucesso', 'Os dados foram inseridos com sucesso!')

        a_nome.delete(0,END)
        a_email.delete(0,END)
        a_telefone.delete(0,END)
        data_nascimento.delete(0,END)
        a_sexo.set('')
        a_cpf.delete(0,END)
        a_turma.set('')

        #Expondo valores na tabela
        mostrar_alunos()

    def atualiza_aluno():
        try:
            tree_itens = tree_aluno.focus()
            tree_dicionario = tree_aluno.item(tree_itens)
            tree_lista = tree_dicionario['values']

            valor_id = tree_lista[0]

            a_nome.delete(0,END)
            a_email.delete(0,END)
            a_telefone.delete(0,END)
            data_nascimento.delete(0,END)
            a_sexo.set('')
            a_cpf.delete(0,END)
            a_turma.set('')

            a_nome.insert(0, tree_lista[1])
            a_email.insert(0, tree_lista[2])
            a_telefone.insert(0, tree_lista[3])
            data_nascimento.insert(0, tree_lista[4])
            a_sexo.set(tree_lista[5])
            a_cpf.insert(0, tree_lista[6])
            a_turma.set(tree_lista[7])

            botao_alterar = None

            def update():
                nonlocal botao_alterar
                nome = a_nome.get()
                email = a_email.get()
                telefone = a_telefone.get()
                data = data_nascimento.get()
                sexo = a_sexo.get()
                cpf = a_cpf.get()
                turma = a_turma.get()
                turma_id = mapa_turmas[turma]

                try:
                    data = datetime.strptime(data, "%m/%d/%y").strftime("%Y-%m-%d")
                except ValueError:
                    messagebox.showerror("Erro", "Data invalida")
                    return

                lista = [nome, email, telefone, data, sexo, cpf, turma_id, valor_id]

                #Verificação de Preenchimento
                for i in lista:
                    if i =="":
                        messagebox.showerror('Erro', 'Preencha todos os campos!')
                        return
            
                #Inserindo os Dados
                comandoSQL.update_alunos(lista)

                messagebox.showinfo('Sucesso', 'Os dados foram inseridos com sucesso!')

                a_nome.delete(0,END)
                a_email.delete(0,END)
                a_telefone.delete(0,END)
                data_nascimento.delete(0,END)
                a_sexo.set('')
                a_cpf.delete(0,END)
                a_turma.set('')

                #Expondo valores na tabela
                mostrar_alunos()
                botao_alterar.destroy()

            botao_alterar = criar_botao(frame_insert, "Alterar", co4, 740, 95, update)

        except IndexError:
            messagebox.showerror('Erro', 'Selecione um dos alunos na tabela')

    def delete_aluno():
        try:
            tree_itens = tree_aluno.focus()
            tree_dicionario = tree_aluno.item(tree_itens)
            tree_lista = tree_dicionario['values']

            valor_id = tree_lista[0]

            comandoSQL.delete_alunos(valor_id)
            messagebox.showinfo('Sucesso', 'Os dados foram Deletados com sucesso!')
            mostrar_alunos()

        except IndexError:
            messagebox.showerror('Erro', 'Selecione um dos alunos na tabela')

    def pesquisa_aluno():
        nome = a_nome_procurar.get().strip()

        if nome == "":
            messagebox.showerror('Erro', 'Digite um nome para Pesquisar')
            return
        
        dados = comandoSQL.verificar_alunos(nome)

        tree_aluno.delete(*tree_aluno.get_children())

        if not dados:
            messagebox.showinfo("Aviso", "nenhum aluno encontrado!")

        for item in dados:
            tree_aluno.insert("", "end", values=item)

    l_nome = Label(frame_insert, text="Nome do Aluno", height=1, anchor=NW, font=('Ivy 10'), bg=co6, fg=co1)
    l_nome.place(x=4, y=10)
    a_nome = Entry(frame_insert, width=45, justify='left', relief='solid')
    a_nome.place(x=7, y=40)

    l_email = Label(frame_insert, text="E-mail", height=1, anchor=NW, font=('Ivy 10'), bg=co6, fg=co1)
    l_email.place(x=4, y=70)
    a_email = Entry(frame_insert, width=45, justify='left', relief='solid')
    a_email.place(x=7, y=100)

    l_telefone = Label(frame_insert, text="Telefone", height=1, anchor=NW, font=('Ivy 10'), bg=co6, fg=co1)
    l_telefone.place(x=4, y=130)
    a_telefone = Entry(frame_insert, width=20, justify='left', relief='solid')
    a_telefone.place(x=7, y=160)

    l_data_nascimento = Label(frame_insert, text="Data de Nascimento", height=1, anchor=NW, font=('Ivy 10'), bg=co6, fg=co1)
    l_data_nascimento.place(x=407, y=10)
    data_nascimento = DateEntry(frame_insert, width =10, background='darkblue', foreground='white', borderwidth=2, year=2025)
    data_nascimento.place(x=410, y=40)

    #Seleção de sexo
    l_sexo = Label(frame_insert, text="Sexo", height=1, anchor=NW, font=('Ivy 10'), bg=co6, fg=co1)
    l_sexo.place(x=257, y=135)
    a_sexo = ttk.Combobox(frame_insert, width=10, font=('Ivy 8 bold'))
    a_sexo['values'] = (' - ', 'M', 'F')
    a_sexo.place(x=260, y=165)

    l_cpf = Label(frame_insert, text="CPF", height=1, anchor=NW, font=('Ivy 10'), bg=co6, fg=co1)
    l_cpf.place(x=407, y=70)
    a_cpf = Entry(frame_insert, width=20, justify='left', relief='solid')
    a_cpf.place(x=410, y=100)

    turmas = comandoSQL.ver_turmas()
    turma_nomes = []
    mapa_turmas = {}

    for i in turmas:
        turma_id = i[0]
        turma_nome = i[1]

        turma_nomes.append(turma_nome)
        mapa_turmas[turma_nome] = turma_id

    l_turma = Label(frame_insert, text="Turma", height=1, anchor=NW, font=('Ivy 10'), bg=co6, fg=co1)
    l_turma.place(x=407, y=135)
    a_turma = ttk.Combobox(frame_insert, width=20, font=('Ivy 8 bold'))
    a_turma['values'] = turma_nomes
    a_turma.place(x=410, y=165)


    l_linha = Label(frame_insert,relief=GROOVE, text='ho', width=1, height=100, anchor="center", font=('Ivy 1'), bg=co1,fg=co1)
    l_linha.place(x=570, y=10)
    l_linha = Label(frame_insert,relief=GROOVE, text='ho', width=1, height=100, anchor="center", font=('Ivy 1'), bg=co1,fg=co1)
    l_linha.place(x=568, y=10)

    l_nomeA = Label(frame_insert, text="Procurar Aluno (por nome)", height=1, anchor=NW, font=('Ivy 10'), bg=co6, fg=co1)
    l_nomeA.place(x=600, y=10)
    a_nome_procurar = Entry(frame_insert, width=20, justify='center', relief='solid', font=('Ivy 10'))
    a_nome_procurar.place(x=603,y=35)
    

    def mostrar_alunos():
        app_nome = Label(frame_tabela, text="Tabela de alunos", height=1, relief="flat", anchor="center", font=('Ivy 10 bold'), bg=co2, fg=co1)
        app_nome.grid(row=0,column=0, pady=(10, 15), sticky="n")

        list_header = ['ID','Aluno','Email','Telefone','Data Nascimento','Sexo','CPF','Turma']
        df_list = comandoSQL.ver_alunos()

        global tree_aluno

        tree_aluno = ttk.Treeview(frame_tabela, selectmode='extended', columns=list_header, show='headings')
        vsb = ttk.Scrollbar(frame_tabela, orient="vertical", command=tree_aluno.yview)
        hsb = ttk.Scrollbar(frame_tabela, orient="horizontal", command=tree_aluno.xview)

        tree_aluno.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        tree_aluno.grid(column=0, row=1, padx=10, sticky='nsew')
        vsb.grid(column=1, row=1, sticky='ns', pady=5)
        hsb.grid(column=0, row=2,sticky='ew', padx=20)


        frame_tabela.grid_rowconfigure(1, weight=12)

        hd=["center","w","w","center","center","center","center","center"]
        h=[30,150,150,70,70,50,50,60]
        n=0

        for col in list_header:
            tree_aluno.heading(col, text=col.title(), anchor="center")
            tree_aluno.column(col, width=h[n], anchor=hd[n])

            n+=1

        for item in df_list:
            tree_aluno.insert('', 'end', values=item)
    
    mostrar_alunos()

    #Botões
    criar_botao(frame_insert, "Salvar", co4, 600, 105, novo_aluno)

    criar_botao(frame_insert, "Atualizar", co7, 600, 135, atualiza_aluno)

    criar_botao(frame_insert, "Deletar", co5, 600, 165, delete_aluno)

    criar_botao(frame_insert, "Verificar", co2, 740, 165, pesquisa_aluno)

    criar_botao(frame_insert, "Tabela", co3, 600, 195, mostrar_alunos)


def adicionar():
    # Criando a janela de cadastro de Cursos e Turmas
    def novo_curso():
        global botao_alterar
        nome = e_nome_curso.get()
        duracao = e_duracao.get()
        preco = e_preco.get()

        lista = [nome, duracao, preco]

        #Verificação de Preenchimento
        for i in lista:
            if i =="":
                messagebox.showerror('Erro', 'Preencha todos os campos!')
                return
            
        #Inserindo os Dados
        comandoSQL.criar_cursos(lista)

        messagebox.showinfo('Sucesso', 'Os dados foram inseridos com sucesso!')

        e_nome_curso.delete(0,END)
        e_duracao.delete(0,END)
        e_preco.delete(0,END)

        #Expondo valores na tabela
        mostrar_cursos()

    def atualiza_cursos():
        try:
            tree_itens = tree_curso.focus()
            tree_dicionario = tree_curso.item(tree_itens)
            tree_lista = tree_dicionario['values']

            valor_id = tree_lista[0]

            e_nome_curso.delete(0,END)
            e_duracao.delete(0,END)
            e_preco.delete(0,END)

            e_nome_curso.insert(0, tree_lista[1])
            e_duracao.insert(0, tree_lista[2])
            e_preco.insert(0, tree_lista[3])

            botao_alterar = None

            def update():
                nonlocal botao_alterar
                nome = e_nome_curso.get()
                duracao = e_duracao.get()
                preco = e_preco.get()

                lista = [nome, duracao, preco, valor_id]

                #Verificação de Preenchimento
                for i in lista:
                    if i =="":
                        messagebox.showerror('Erro', 'Preencha todos os campos!')
                        return
            
                #Inserindo os Dados
                comandoSQL.update_cursos(lista)

                messagebox.showinfo('Sucesso', 'Os dados foram inseridos com sucesso!')

                e_nome_curso.delete(0,END)
                e_duracao.delete(0,END)
                e_preco.delete(0,END)

                #Expondo valores na tabela
                mostrar_cursos()
                botao_alterar.destroy()

            botao_alterar = criar_botao(frame_insert, "Alterar", co4, 270, 80, update)

        except IndexError:
            messagebox.showerror('Erro', 'Selecione um dos cursos na tabela')
        
    def delete_curso():
        try:
            tree_itens = tree_curso.focus()
            tree_dicionario = tree_curso.item(tree_itens)
            tree_lista = tree_dicionario['values']

            valor_id = tree_lista[0]

            comandoSQL.delete_cursos(valor_id)
            messagebox.showinfo('Sucesso', 'Os dados foram Deletados com sucesso!')
            mostrar_cursos()

        except IndexError:
            messagebox.showerror('Erro', 'Selecione um dos cursos na tabela')

    l_nome = Label(frame_insert, text="Nome do Curso", height=1, anchor=NW, font=('Ivy 10'), bg=co6, fg=co1)
    l_nome.place(x=4, y=10)
    e_nome_curso = Entry(frame_insert, width=35, justify='left', relief='solid')
    e_nome_curso.place(x=7, y=40)

    l_duracao = Label(frame_insert, text="Duração", height=1, anchor=NW, font=('Ivy 10'), bg=co6, fg=co1)
    l_duracao.place(x=4, y=70)
    e_duracao = Entry(frame_insert, width=20, justify='left', relief='solid')
    e_duracao.place(x=7, y=100)

    l_preco = Label(frame_insert, text="Preço", height=1, anchor=NW, font=('Ivy 10'), bg=co6, fg=co1)
    l_preco.place(x=4, y=130)
    e_preco = Entry(frame_insert, width=20, justify='left', relief='solid')
    e_preco.place(x=7, y=160)


    frame_tabela_cursos = Frame(frame_tabela, width=300, height=200, bg=co2)
    frame_tabela_cursos.grid(row=0, column=0, sticky=NSEW)

    l_linha = Label(frame_insert,relief=GROOVE, text='ho', width=1, height=100, anchor="center", font=('Ivy 1'), bg=co1,fg=co1)
    l_linha.place(x=378, y=10)
    l_linha = Label(frame_insert,relief=GROOVE, text='ho', width=1, height=100, anchor="center", font=('Ivy 1'), bg=co1,fg=co1)
    l_linha.place(x=376, y=10)

    l_linha = Label(frame_tabela,relief=GROOVE, text='ho', width=1, height=100, anchor="center", font=('Ivy 1'), bg=co1,fg=co1)
    l_linha.place(x=374, y=10)
    l_linha = Label(frame_tabela,relief=GROOVE, text='ho', width=1, height=100, anchor="center", font=('Ivy 1'), bg=co1,fg=co1)
    l_linha.place(x=372, y=10)

    frame_tabela_turmas = Frame(frame_tabela, width=300, height=200, bg=co2)
    frame_tabela_turmas.grid(row=0, column=2, padx=50, sticky=NSEW)

    def mostrar_cursos():
        app_nome = Label(frame_tabela_cursos, text="Tabela de cursos", height=1, relief="flat", anchor="center", font=('Ivy 10 bold'), bg=co2, fg=co1)
        app_nome.grid(row=0,column=0, pady=(10, 15), sticky="n")

        list_header = ['ID','Curso','Duração','Preço']

        df_list = comandoSQL.ver_cursos()

        global tree_curso

        tree_curso = ttk.Treeview(frame_tabela_cursos, selectmode='extended', columns=list_header, show='headings')
        vsb = ttk.Scrollbar(frame_tabela_cursos, orient="vertical", command=tree_curso.yview)
        hsb = ttk.Scrollbar(frame_tabela_cursos, orient="horizontal", command=tree_curso.xview)

        tree_curso.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        tree_curso.grid(column=0, row=1, padx=10, sticky='nsew')
        vsb.grid(column=1, row=1, sticky='ns', pady=5)
        hsb.grid(column=0, row=2,sticky='ew', padx=20)


        frame_tabela_cursos.grid_rowconfigure(1, weight=12)

        hd=["nw","nw","e","e"]
        h=[30,150,80,60]
        n=0

        for col in list_header:
            tree_curso.heading(col, text=col.title(), anchor=NW)
            tree_curso.column(col, width=h[n], anchor=hd[n])

            n+=1

        for item in df_list:
            tree_curso.insert('', 'end', values=item)
    
    mostrar_cursos()

    #Botões
    criar_botao(frame_insert, "Salvar", co4, 200, 135, novo_curso)

    criar_botao(frame_insert, "Atualizar", co7, 200, 165, atualiza_cursos)

    criar_botao(frame_insert, "Deletar", co5, 200, 195, delete_curso)

    # Criando tabela Turmas
    def nova_turma():
        nome = e_nome_turma.get()
        curso = c_curso.get()
        data = data_inicio.get()
        curso_id = mapa_cursos[curso]

        try:
            data = datetime.strptime(data, "%m/%d/%y").strftime("%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Erro", "Data invalida")
            return

        lista = [nome, curso_id, data]

        #Verificação de Preenchimento
        for i in lista:
            if i =="":
                messagebox.showerror('Erro', 'Preencha todos os campos!')
                return
            
        #Inserindo os Dados
        
        comandoSQL.criar_turmas(lista)

        messagebox.showinfo('Sucesso', 'Os dados foram inseridos com sucesso!')

        e_nome_curso.delete(0,END)
        c_curso.set('')
        data_inicio.delete(0,END)

        #Expondo valores na tabela
        mostrar_turmas()

    def atualiza_turmas():
        try:
            tree_itens = tree_turma.focus()
            tree_dicionario = tree_turma.item(tree_itens)
            tree_lista = tree_dicionario['values']

            valor_id = tree_lista[0]

            e_nome_turma.delete(0,END)
            c_curso.delete(0,END)
            data_inicio.delete(0,END)

            e_nome_turma.insert(0, tree_lista[1])
            c_curso.insert(0, tree_lista[2])
            data_inicio.insert(0, tree_lista[3])

            botao_alterar = None

            def update():
                nonlocal botao_alterar
                nome = e_nome_turma.get()
                curso = c_curso.get()
                data = data_inicio.get()
                curso_id = mapa_cursos[curso]

                try:
                    data = datetime.strptime(data, "%m/%d/%y").strftime("%Y-%m-%d")
                except ValueError:
                    messagebox.showerror("Erro", "Data invalida")
                    return

                lista = [nome, curso_id, data, valor_id]

                #Verificação de Preenchimento
                for i in lista:
                    if i =="":
                        messagebox.showerror('Erro', 'Preencha todos os campos!')
                        return
            
                #Inserindo os Dados
                comandoSQL.update_turmas(lista)

                messagebox.showinfo('Sucesso', 'Os dados foram inseridos com sucesso!')

                e_nome_turma.delete(0,END)
                c_curso.delete(0,END)
                data_inicio.delete(0,END)

                #Expondo valores na tabela
                mostrar_turmas()
                botao_alterar.destroy()

            botao_alterar = criar_botao(frame_insert, "Alterar", co4, 650, 80, update)

        except IndexError:
            messagebox.showerror('Erro', 'Selecione um dos cursos na tabela')


    def delete_turma():
        try:
            tree_itens = tree_turma.focus()
            tree_dicionario = tree_turma.item(tree_itens)
            tree_lista = tree_dicionario['values']

            valor_id = tree_lista[0]

            comandoSQL.delete_turmas(valor_id)
            messagebox.showinfo('Sucesso', 'Os dados foram Deletados com sucesso!')
            mostrar_turmas()

        except IndexError:
            messagebox.showerror('Erro', 'Selecione uma das turmas na tabela')

    l_nome = Label(frame_insert, text="Nome da Turma", height=1, anchor=NW, font=('Ivy 10'), bg=co6, fg=co1)
    l_nome.place(x=404, y=10)
    e_nome_turma = Entry(frame_insert, width=35, justify='left', relief='solid')
    e_nome_turma.place(x=407, y=40)

    cursos = comandoSQL.ver_cursos()
    curso_nomes = []
    mapa_cursos = {}

    for i in cursos:
        curso_id = i[0]
        curso_nome = i[1]

        curso_nomes.append(curso_nome)
        mapa_cursos[curso_nome] = curso_id

    l_curso = Label(frame_insert, text="Curso", height=1, anchor=NW, font=('Ivy 10'), bg=co6, fg=co1)
    l_curso.place(x=404, y=70)
    c_curso = ttk.Combobox(frame_insert, width=20, font=('Ivy 8 bold'))
    c_curso['values'] = curso_nomes
    c_curso.place(x=407, y=100)

    l_data_inicio = Label(frame_insert, text="Data de Inicio", height=1, anchor=NW, font=('Ivy 10'), bg=co6, fg=co1)
    l_data_inicio.place(x=406, y=130)
    data_inicio = DateEntry(frame_insert, width =10, background='darkblue', foreground='white', borderwidth=2, year=2025)
    data_inicio.place(x=407, y=160)

    #Tabela Turmas
    def mostrar_turmas():
        app_nome = Label(frame_tabela_turmas, text="Tabela de turmas", height=1, relief="flat", anchor="center", font=('Ivy 10 bold'), bg=co2, fg=co1)
        app_nome.grid(row=0,column=0, pady=(10,15), sticky="n")

        list_header = ['ID','Turma','Curso','Data de Inicio']

        df_list = comandoSQL.ver_turmas()

        global tree_turma

        tree_turma = ttk.Treeview(frame_tabela_turmas, selectmode='extended', columns=list_header, show='headings')
        vsb = ttk.Scrollbar(frame_tabela_turmas, orient="vertical", command=tree_turma.yview)
        hsb = ttk.Scrollbar(frame_tabela_turmas, orient="horizontal", command=tree_turma.xview)

        tree_turma.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        tree_turma.grid(column=0, row=1, padx=10, sticky='nsew')
        vsb.grid(column=1, row=1, sticky='ns', pady=5)
        hsb.grid(column=0, row=2,sticky='ew', padx=20)

        frame_tabela_turmas.grid_rowconfigure(0, weight=12)

        hd=["nw","nw","e","e"]
        h=[30,100,80,80]
        n=0

        for col in list_header:
            tree_turma.heading(col, text=col.title(), anchor=NW)
            tree_turma.column(col, width=h[n], anchor=hd[n])

            n+=1

        for item in df_list:
            tree_turma.insert('', 'end', values=item)
    
    mostrar_turmas()

    #Botões
    criar_botao(frame_insert, "Salvar", co4, 550, 135, nova_turma)

    criar_botao(frame_insert, "Atualizar", co7, 550, 165, atualiza_turmas)

    criar_botao(frame_insert, "Deletar", co5, 550, 195, delete_turma)

def control(i):
    if i == 'cadastro':
        for widget in frame_insert.winfo_children():
            widget.destroy()
        
        for widget in frame_tabela.winfo_children():
            widget.destroy()
        
        alunos()

    if i == 'adicionar':
        for widget in frame_insert.winfo_children():
            widget.destroy()

        for widget in frame_tabela.winfo_children():
            widget.destroy()

        adicionar()

alunos()
janela.mainloop()