from database import cursor, conn
import sqlite3

class Console:
    
    def __init__(self, nomeConsole):
        self.nomeConsole = nomeConsole.title()
        
    # INSERT
    def insert_console(self):
        cursor.execute("INSERT INTO console(nomeConsole) VALUES (?);", (self.nomeConsole,))
        conn.commit()
        
    # SELECT
    @staticmethod
    def search_console():
        cursor.execute("SELECT * FROM console;")
        res = cursor.fetchall()
        if res:
            print(f"ID\tNome")
            for res in res:
                print(f"{res[0]}\t{res[1]}")
    
    # UPDATE  
    @staticmethod
    def update_console(nomeConsole, idConsole):
        cursor.execute("UPDATE console SET nomeConsole = ? WHERE idConsole = ?;", (nomeConsole, idConsole))
        conn.commit()
        
    # DELETE
    @staticmethod
    def delete_console(Id):
        cursor.execute("DELETE FROM console WHERE idConsole = ?;", (Id,))
        conn.commit()
        
        
    # SELECT WHERE
    # @staticmethod
    # def search_console(nome):
    #     nomeNovo = "%" + nome + "%"
    #     cursor.execute("SELECT * FROM console WHERE nomeConsole LIKE ?;", (nomeNovo,))
    #     res = cursor.fetchall()
    #     if res:
    #         print(f"\nID\tNome Completo")
    #         for res in res:
    #             print(f"{res[0]}\t{res[1]}")