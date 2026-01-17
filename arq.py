import mysql.connector

class Aluno:
    def __init__(self, nome, n1, n2, n3, n4):
        self.nome = nome
        self.n1, self.n2, self.n3, self.n4 = n1, n2, n3, n4
        self.media = (n1 + n2 + n3 + n4) / 4
        self.status = "Aprovado" if self.media >= 7.0 else "Reprovado"

    def salvar(self):
        try:
            
            conexao = mysql.connector.connect(
                host="127.0.0.1",
                port=3306,
                user="root",
                password="", 
                database="notas"
            )
            
            cursor = conexao.cursor()
            sql = "INSERT INTO aluno (nome, nota1, nota2, nota3, nota4, media, status) VALUES (%s, %s, %s, %s, %s, %s, %s)"
            valores = (self.nome, self.n1, self.n2, self.n3, self.n4, self.media, self.status)
            
            cursor.execute(sql, valores)
            conexao.commit()
            
            print(f"\n os dados de {self.nome} foram Salvos.")
            print(f"Média: {self.media} // Situação: {self.status}")

        except mysql.connector.Error as erro:
            print(f" Erro ao conectar: {erro}")
        finally:
            if 'conexao' in locals() and conexao.is_connected():
                cursor.close()
                conexao.close()


nome = input("Nome do Discente: ")
n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))
n3 = float(input("Nota 3: "))
n4 = float(input("Nota 4: "))


aluno_obj = Aluno(nome, n1, n2, n3, n4)
aluno_obj.salvar()