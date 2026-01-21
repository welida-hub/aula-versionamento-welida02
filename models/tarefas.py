from database import *

class tarefa:
    def_init_(self, titulo, concluido = false, id = none):
    self.titulo = titulo
    self.concluido = concluido
    self.id = id
    self.db = database()

    def save(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("insert into tarefas (titulo, concluido)values (?, ?)",(self.titulo, self.concluido))
        conn.commit() 
        self.id = cursor.lastrowid
        conn.close()

    def to_dict(self):
        return{
            'id': self,id,
            'titulo':self,titulo,
            'concluido':self.concluido}


    @classmethod
    def find_all(cls):
        conn = database.get_connection()
        cursor = conn.cursor()
        cursor.execute('selete * from tarefas')
        registros = cursor.fetchall(
        conn.close()

            odject_list =[]
        for linha in regisros:
        id_banco, titulo_banco, status_banco = linha
        nova_tarefa = cls(titulo_banco, status_banco, id_banco
        objeto_list.append(nova_tarefa)  

        return object_list
        )
        )

        
