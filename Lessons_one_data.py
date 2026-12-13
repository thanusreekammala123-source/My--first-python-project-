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
    print(
        f"{project['team']} created "
        f"{project['idea']} with "
        f"{project['users_ai']} AI users "
        f"and scored {project['score']}."
    )