import random
import sqlite3

DB_FILE = "game.db"


def init_db():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS games (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            difficulty INTEGER,
            attempts INTEGER
        )
    """
    )

    conn.commit()
    conn.close()



def print_greeting():
    print("\n\n Welcome to Number Guessing Game \n")


def print_menu():
    print("Select Difficulty Levels ")
    print("1. Easy Range(1 to 20), 10 Attempts")
    print("2. Medium Range(1 to 50), 8 Attempts")
    print("3. Hard Range(1 to 100), 5 Attempts")

def get_difficulty_level():
    difficulty = int(input("Enter your level (1/2/3) :"))
    return difficulty

def get_min_max_attempts_for_difficulty_level(difficulty_level):
    if difficulty_level == 1:
        min_value, max_value, max_attempts = 1, 20, 10
    elif difficulty_level == 2:
        min_value, max_value, max_attempts = 1, 50, 8
    elif difficulty_level == 3:
        min_value, max_value, max_attempts = 1, 100, 5
    return min_value, max_value, max_attempts

def get_random_number(min_value, max_value):
    secret_value = random.randint(min_value, max_value)
    return secret_value

def save_to_sqlite(name, difficulty, attempts):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO games ( name, difficulty, attempts) VALUES (?, ?, ?)
    """, (name, difficulty, attempts))
    conn.commit()
    conn.close()


def play():
    difficulty = get_difficulty_level()
    min_value, max_value, max_attempts = get_min_max_attempts_for_difficulty_level(difficulty)
    secret_number = get_random_number(min_value, max_value)

    atempts = max_attempts
    while atempts > 0:
        guess = int(input("Enter your predicted value : "))
        atempts -= 1 # atempts = atempts - 1

        if guess < secret_number:
            print("Too Low !!! Try another number \n")
        elif guess > secret_number:
            print("Too High !!! Try another number\n")
        else:
            print(f"Congratulations !!! you have found the number in {max_attempts - atempts}")
            name = input("Enter player Name : ")
            save_to_sqlite(name, difficulty, max_attempts - atempts)
            break
    if atempts == 0:
        print("Sorry !! you have consumed all atempts \n")
    

# https://excalidraw.com/#json=KVwC2a90IWTFgVlSSDI07,JCGe_uQnl_DhAKg1aEgLiQ
def play_again():
    pass


def number_guessing_game():
    init_db()
    print_greeting()
    print_menu()
    play()
    play_again()

if __name__ == "__main__":
    number_guessing_game()