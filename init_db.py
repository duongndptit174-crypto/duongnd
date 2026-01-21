import sqlite3

def init_db():
    conn = sqlite3.connect('games.db')
    cursor = conn.cursor()

    # Reset tables to new schema
    cursor.execute('DROP TABLE IF EXISTS daily_ranks')
    cursor.execute('DROP TABLE IF EXISTS games')

    # Table 1: Game Metadata
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS games (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            publisher TEXT,
            icon TEXT,
            category TEXT
        )
    ''')

    # Table 2: Daily Rankings & Stats
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS daily_ranks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            game_id INTEGER,
            rank INTEGER,
            record_date DATE,
            trend TEXT,
            rating REAL,
            FOREIGN KEY (game_id) REFERENCES games (id)
        )
    ''')

    # Sample Data
    games_sample = [
        (1, 'Tam Quốc: Kỷ Băng Hà', 'VNG Games', 'https://play-lh.googleusercontent.com/y8XqCxhg5S0NExf_1yK_M8M_S_A-S_S_S-S', 'Chiến thuật'),
        (2, 'Liên Quân Mobile', 'Garena', 'https://play-lh.googleusercontent.com/6J7h1v8h_S-S_S-S', 'MOBA'),
        (3, 'Tình Kiếm 3D', 'Funtap', 'https://play-lh.googleusercontent.com/8J7h1v8h_S-S_S-S', 'Nhập vai')
    ]

    ranks_sample = [
        # Game 1 history
        (1, 1, '2026-01-19', 'up', 4.8),
        (1, 2, '2026-01-20', 'down', 4.8),
        (1, 1, '2026-01-21', 'up', 4.9),
        # Game 2 history
        (2, 2, '2026-01-20', 'stable', 4.7),
        (2, 2, '2026-01-21', 'stable', 4.7),
        # Game 3 history
        (3, 3, '2026-01-21', 'up', 4.5)
    ]

    cursor.executemany('INSERT OR REPLACE INTO games VALUES (?, ?, ?, ?, ?)', games_sample)
    cursor.executemany('INSERT INTO daily_ranks (game_id, rank, record_date, trend, rating) VALUES (?, ?, ?, ?, ?)', ranks_sample)

    conn.commit()
    conn.close()
    print("Database initialized with historical support.")

if __name__ == "__main__":
    init_db()
