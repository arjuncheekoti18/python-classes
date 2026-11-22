grade = lambda mark: "Pass" if mark >= 35 else "Fail"
for _ in range(3):
    mark = int(input())
    print(f"{mark}: {grade(mark)}")

n = int(input())
movies = []
for _ in range(n):
    name = input()
    rating = int(input())
    movies.append({"name": name, "rating": rating})
movies.sort(key=lambda movie: movie["rating"], reverse=True)
for movie in movies:
    print(f"{movie['name']} - {movie['rating']}")

scores = [int(s) for s in input().split()]
print("Original:", scores)
highest_first = sorted(scores, reverse=True)
print("Highest first:", highest_first)

games = {
    1: {"id": 1, "name": "Chess Master", "size": 120, "installed": False},
    2: {"id": 2, "name": "Cricket Blast", "size": 850, "installed": False},
    3: {"id": 3, "name": "Puzzle Land", "size": 300, "installed": True},
}
def display(game: dict):
    for key, value in game.items():
        print(f"{key.title()}: {value}")
game_id = int(input())
if game_id in games:
    games[game_id]["installed"] = True
    print("Game installed...")
    display(games[game_id])
else:
    print("Game not found")

fridge = {
    1: {"id": 1, "item": "Milk", "expired": True},
    2: {"id": 2, "item": "Apples", "expired": False},
    3: {"id": 3, "item": "Curd", "expired": True},
    4: {"id": 4, "item": "Eggs", "expired": False},
    5: {"id": 5, "item": "Paneer", "expired": True},
}

expired_ids = [id_ for id_, item in fridge.items() if item["expired"]]
count = len(expired_ids)
for id_ in expired_ids:
    del fridge[id_]
print(f"{count} items were thrown away...")
for id_ in sorted(fridge):
    print(fridge[id_]["item"])