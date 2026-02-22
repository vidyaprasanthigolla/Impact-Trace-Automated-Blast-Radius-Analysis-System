def get_user():
    return {"id": 1, "name": "Alex"}

def process_user():
    user = get_user()
    print(user["name"])