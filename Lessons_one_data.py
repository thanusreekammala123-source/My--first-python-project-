projects = [
    {
        "team": "Team Alpha",
        "idea": "AI Study Assistant",
        "users_ai": 120,
        "score": 85
    },
    {
        "team": "Team Beta",
        "idea": "Smart Farming",
        "users_ai": 90,
        "score": 92
    },
    {
        "team": "Team Gamma",
        "idea": "AI Healthcare",
        "users_ai": 150,
        "score": 95
    }
]

for project in projects:
    print("{} created {} with {} AI users and scored {}.".format(
        project["team"],
        project["idea"],
        project["users_ai"],
        project["score"]
    