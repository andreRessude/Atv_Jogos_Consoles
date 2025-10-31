from database import cursor, conn
import sqlite3

class Jogo:
    
    def __init__(self, nomeJogo, anoLancamento, consoleId):
        self.nomeJogo = nomeJogo
        self.anoLancamento = anoLancamento
        self.consoleId = consoleId

    # INSERT
    def insert_jogo(self):
        cursor.execute("INSERT INTO jogo(nomeJogo, anoLancamento, consoleId) VALUES (?, ?, ?);", (self.nomeJogo, self.anoLancamento, self.consoleId, ))
        conn.commit()
    
    # # SELECT
    # @staticmethod
    # def search_jogo():
    #     cursor.execute("SELECT * FROM jogo;")
    #     res = cursor.fetchall()
    #     if res:
    #         print(f"|idJogo\t|Nome\t|Lancamento\t|sIdConsole")
    #         for res in res:
    #             print(f"{res[0]}\t{res[1]}\t{res[2]}\t{res[3]}")

    # SELECT com o JOIN
    @staticmethod
    def search_jogo():
        cursor.execute("""SELECT j.idJogo, j.nomeJogo, j.anoLancamento, c.nomeConsole
                        FROM jogo j
                        INNER JOIN console c 
                        ON j.consoleId = c.idConsole;""")
        res = cursor.fetchall()
        if res:
            print(f"|idJogo\t|Nome\t|Lancamento\t|Console") 
            for row in res:
                print(f"{row[0]}\t{row[1]}\t{row[2]}\t{row[3]}")

    # UPDATE  
    @staticmethod
    def update_jogo(campo, novoValor, idJogo):
        cursor.execute(f"UPDATE jogo SET {campo} = ? WHERE idJogo = ?;", (novoValor, idJogo))
        conn.commit()

    # METODO DELETE
    @staticmethod
    def delete_jogo(Id):
        cursor.execute("DELETE FROM jogo WHERE idJogo = ?;", (Id,))
        conn.commit()