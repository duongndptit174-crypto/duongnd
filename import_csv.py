import sqlite3
import csv
import os

def import_csv_to_db(csv_file='games_import.csv', db_file='games.db'):
    if not os.path.exists(csv_file):
        print(f"Lỗi: Không tìm thấy tệp {csv_file}")
        return

    try:
        conn = sqlite3.connect(db_file)
        cursor = conn.cursor()

        with open(csv_file, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # 1. Update Game Metadata
                cursor.execute('''
                    INSERT OR REPLACE INTO games (id, name, publisher, icon, category)
                    VALUES (?, ?, ?, ?, ?)
                ''', (row['id'], row['name'], row['publisher'], row['icon'], row['category']))

                # 2. Insert Daily Rank (Check if already exists for that day to avoid duplicate)
                cursor.execute('''
                    SELECT id FROM daily_ranks WHERE game_id = ? AND record_date = ?
                ''', (row['id'], row['date']))
                existing = cursor.fetchone()

                if existing:
                    cursor.execute('''
                        UPDATE daily_ranks SET rank = ?, trend = ?, rating = ?
                        WHERE id = ?
                    ''', (row['rank'], row['trend'], row['rating'], existing[0]))
                else:
                    cursor.execute('''
                        INSERT INTO daily_ranks (game_id, rank, record_date, trend, rating)
                        VALUES (?, ?, ?, ?, ?)
                    ''', (row['id'], row['rank'], row['date'], row['trend'], row['rating']))

        conn.commit()
        print(f"Success: Synced data from {csv_file} to {db_file}")
        conn.close()
    except Exception as e:
        print(f"Import error: {str(e)}")

if __name__ == "__main__":
    import_csv_to_db()
