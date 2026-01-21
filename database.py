

class database:
    def __init__(self, db_name = "tarefas.db"):
    self.db_name = db_name

    def get_connection(self):
        return sqlite3.connet(self.db_name)
    
    def init_database(self):
        conn = self.get_connection()
        curson = conn.cursor()
        cursor.execute("""
                       create table if no exists tarefas (
                       id integer primary key
                       autoincrement,
                       titulo text not null,
                       concluido boolean not null
                       default 0
                                           
                       )                       
                      """ )
        conn.commit()
        conn.close()
                  
database = database()