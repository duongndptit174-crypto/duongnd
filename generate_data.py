import csv
import random
from datetime import datetime, timedelta

def generate_fake_data(total_games=150, games_per_day=100, days=30):
    """
    Generate fake game ranking data.
    - total_games: Total pool of games (150)
    - games_per_day: Random selection for each day's ranking (100)
    - days: Number of days of history (30)
    """
    
    # 150 realistic game names
    game_names = [
        "Vương Giả Vinh Diệu", "Liên Quân Mobile", "PUBG Mobile", "Genshin Impact", "Roblox",
        "Candy Crush Saga", "Coin Master", "Clash of Clans", "Free Fire", "Among Us",
        "Minecraft", "Subway Surfers", "Wild Rift", "Brawl Stars", "Call of Duty Mobile",
        "Honkai Star Rail", "Rise of Kingdoms", "Pokemon GO", "Clash Royale", "Gardenscapes",
        "Homescapes", "Lords Mobile", "State of Survival", "Empires & Puzzles", "Raid Shadow Legends",
        "Mobile Legends", "Arena of Valor", "Stumble Guys", "Royal Match", "Toon Blast",
        "Township", "Fishdom", "8 Ball Pool", "Ludo King", "Wordle",
        "Monopoly GO", "Last War Survival", "Top War", "Evony", "Age of Origins",
        "Whiteout Survival", "Puzzles & Survival", "Merge Mansion", "June's Journey", "Hay Day",
        "Dragon City", "Monster Legends", "Plants vs Zombies 2", "Angry Birds 2", "Fruit Ninja",
        "Temple Run 2", "Jetpack Joyride", "Crossy Road", "Doodle Jump", "Cut the Rope",
        "Geometry Dash", "Flappy Bird Clone", "Snake.io", "Paper.io", "Agar.io",
        "Slither.io", "Hole.io", "Crowd City", "Helix Jump", "Stack Ball",
        "Tiles Hop", "Fire Balls 3D", "Color Road", "Knife Hit", "Bottle Flip 3D",
        "Happy Glass", "Love Balls", "Brain Out", "Brain Test", "IQ Test",
        "Draw Climber", "Scribble Rider", "Aquapark.io", "Human Run", "Join Clash",
        "Arrow Hit", "Archer Hero", "Mr Bullet", "Sniper 3D", "Cover Fire",
        "NOVA Legacy", "Shadowgun Legends", "Dead Trigger 2", "Into the Dead", "Zombie Tsunami",
        "Plants vs Zombies", "Tower Defense", "Kingdom Rush", "Bloons TD 6", "Arknights",
        "Azur Lane", "Girls' Frontline", "Blue Archive", "Nikke", "CounterSide",
        "Punishing Gray Raven", "Tower of Fantasy", "Wuthering Waves", "Zenless Zone Zero", "Reverse 1999",
        "Path to Nowhere", "Limbus Company", "Honkai Impact 3rd", "Tears of Themis", "Love and Deepspace",
        "Mr Love Queens Choice", "Twisted Wonderland", "Ensemble Stars", "A3!", "IDOLiSH7",
        "BanG Dream", "Love Live", "Project Sekai", "D4DJ", "Arcaea",
        "Phigros", "Cytus II", "Lanota", "Deemo", "Voez",
        "Dynamix", "Ravon", "Rotaeno", "MuseDash", "Thumper",
        "Alto's Odyssey", "Monument Valley 2", "Florence", "Gris", "Sky Children of Light",
        "Journey", "Limbo", "Inside", "Dead Cells", "Hades",
        "Vampire Survivors", "Brotato", "Slay the Spire", "Luck be a Landlord", "Balatro",
        "Tetris", "2048", "Threes", "Sudoku", "Chess.com"
    ]
    
    publishers = [
        "Tencent", "NetEase", "Garena", "Supercell", "King", "Playrix", "Moon Active",
        "HoYoverse", "Lilith Games", "Krafton", "Riot Games", "Activision", "EA", "Ubisoft",
        "Square Enix", "Bandai Namco", "Sega", "Capcom", "Konami", "Nexon"
    ]
    
    categories = [
        "MOBA", "Battle Royale", "RPG", "Strategy", "Puzzle", "Casual", "Action",
        "Simulation", "Adventure", "Racing", "Sports", "Card", "Music", "Idle"
    ]
    
    # Create the full pool of 150 games
    all_games = []
    for i in range(total_games):
        all_games.append({
            "id": i + 1,
            "name": game_names[i],
            "publisher": random.choice(publishers),
            "category": random.choice(categories),
            "icon": f"https://api.dicebear.com/7.x/identicon/svg?seed={game_names[i].replace(' ', '')}"
        })
    
    start_date = datetime.now() - timedelta(days=days-1)
    
    with open('games_import.csv', mode='w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['id', 'date', 'rank', 'name', 'publisher', 'icon', 'category', 'trend', 'rating'])
        
        for d in range(days):
            current_date = (start_date + timedelta(days=d)).strftime('%Y-%m-%d')
            
            # Randomly select 100 games from 150 for this day's ranking
            daily_games = random.sample(all_games, games_per_day)
            
            # Shuffle to create random ranks 1-100
            random.shuffle(daily_games)
            
            for rank, game in enumerate(daily_games, start=1):
                trend = random.choice(['up', 'down', 'stable'])
                rating = round(random.uniform(4.0, 5.0), 1)
                
                writer.writerow([
                    game['id'], 
                    current_date, 
                    rank, 
                    game['name'], 
                    game['publisher'], 
                    game['icon'], 
                    game['category'], 
                    trend, 
                    rating
                ])
    
    print(f"Generated data: {total_games} games pool, {games_per_day} games per day, {days} days")
    print(f"Total records: {games_per_day * days}")

if __name__ == "__main__":
    generate_fake_data()
