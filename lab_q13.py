import json
from contextlib import contextmanager

profile = {
    "name":"Argha Ghosh",
    "experience":"8 years",
    "skills": ["Python","Laravel","SQL"]
}

with open("profile.json","w") as file:
    json.dump(profile,file,indent=2)

with open("profile.json","r") as file:
    loaded_data = json.load(file)


print("Loded json content :", loaded_data["skills"])

@contextmanager
def fake_db_transaction():
    print("Transaction started")
    try:
        yield "db_session"
        print("1. Db transaction started")
    except Exception as arr :
        print("2. DB transaction stopped due to error :", arr)
    finally :
        print("3. DB connection close safely")

with fake_db_transaction () as db:
    print(" Savaing order using",db)

with fake_db_transaction() as db:
    print("Starting payment transaction using",db)
    raise ValueError ("Card declined")

