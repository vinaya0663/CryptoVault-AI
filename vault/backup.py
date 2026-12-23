import json

def create_backup(credentials):

    data = []

    for item in credentials:

        data.append({
            "website": item.website,
            "username": item.username,
            "password": item.password
        })

    with open("backup.json", "w") as file:
        json.dump(data, file, indent=4)

    return "Backup Created"