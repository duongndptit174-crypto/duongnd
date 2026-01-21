from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import sqlite3
import urllib.parse

class GameAPIHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Add CORS headers
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()

        parsed_path = urllib.parse.urlparse(self.path)
        query = urllib.parse.parse_qs(parsed_path.query)

        if parsed_path.path == '/api/dates':
            conn = sqlite3.connect('games.db')
            cursor = conn.cursor()
            cursor.execute('SELECT DISTINCT record_date FROM daily_ranks ORDER BY record_date DESC')
            dates = [r[0] for r in cursor.fetchall()]
            conn.close()
            self.wfile.write(json.dumps(dates).encode())

        elif parsed_path.path == '/api/games':
            date_param = query.get('date', [None])[0]
            conn = sqlite3.connect('games.db')
            cursor = conn.cursor()
            
            if date_param:
                print(f"DEBUG: Fetching rankings for date: {date_param}")
                cursor.execute('''
                    SELECT g.id, g.name, g.publisher, g.icon, g.category, r.rank, r.trend, r.rating, r.record_date
                    FROM games g
                    JOIN daily_ranks r ON g.id = r.game_id
                    WHERE r.record_date = ?
                    ORDER BY r.rank ASC
                ''', (date_param,))
            else:
                print("DEBUG: Fetching latest rankings (all games)")
                cursor.execute('''
                    SELECT g.id, g.name, g.publisher, g.icon, g.category, r.rank, r.trend, r.rating, r.record_date
                    FROM games g
                    JOIN daily_ranks r ON g.id = r.game_id
                    WHERE r.record_date = (SELECT MAX(record_date) FROM daily_ranks WHERE game_id = g.id)
                    ORDER BY r.rank ASC
                ''')
                
            rows = cursor.fetchall()
            games = []
            for r in rows:
                games.append({
                    "id": r[0], "name": r[1], "org_name": r[2], "icon": r[3],
                    "category": r[4], "rank": r[5], "trend": r[6], "rating": r[7], "date": r[8]
                })
            conn.close()
            self.wfile.write(json.dumps(games).encode())

        elif parsed_path.path == '/api/history':
            # Returns historical ranks for a specific game
            game_id = query.get('id', [None])[0]
            if not game_id:
                self.wfile.write(json.dumps({"error": "Missing id"}).encode())
                return
            
            conn = sqlite3.connect('games.db')
            cursor = conn.cursor()
            cursor.execute('''
                SELECT record_date, rank FROM daily_ranks 
                WHERE game_id = ? 
                ORDER BY record_date ASC
            ''', (game_id,))
            rows = cursor.fetchall()
            history = [{"date": r[0], "rank": r[1]} for r in rows]
            conn.close()
            self.wfile.write(json.dumps(history).encode())

def run(server_class=HTTPServer, handler_class=GameAPIHandler):
    import os
    port = int(os.environ.get('PORT', 8080))
    server_address = ('', port)
    # Enable address reuse to avoid "Address already in use" errors
    server_class.allow_reuse_address = True
    httpd = server_class(server_address, handler_class)
    print(f"API Server running on port {port} (Historical Support)...")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
        httpd.server_close()

if __name__ == '__main__':
    run()
