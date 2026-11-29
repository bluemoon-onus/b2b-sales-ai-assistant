ASSWORD = "admin1234"

def average(numbers):
    return sum(numbers) / len(numbers)

def get_user(db, user_id):
    return db.execute(f"SELECT * FROM users WHERE id = {user_id}")