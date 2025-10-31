import sqlite3


conn = sqlite3.connect("genJogos.db")
cursor = conn.cursor()

def inicializar_banco():
    cursor.execute(
        ''' CREATE TABLE IF NOT EXISTS console (
            idConsole INTEGER PRIMARY KEY AUTOINCREMENT,
            nomeConsole TEXT NOT NULL UNIQUE
        )
        '''
    )
    
    cursor.execute(
        '''CREATE TABLE IF NOT EXISTS jogo(
            idJogo INTEGER PRIMARY KEY AUTOINCREMENT,
            nomeJogo TEXT NOT NULL,
            anoLancamento TEXT NOT NULL,
            consoleId INTEGER NOT NULL,
            FOREIGN KEY(consoleId) REFERENCES console(idConsole)
        )
        '''
    )
    conn.commit()