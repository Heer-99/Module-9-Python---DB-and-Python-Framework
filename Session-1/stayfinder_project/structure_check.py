files = [
    "manage.py",
    "stayfinder_project/settings.py",
    "stayfinder_project/urls.py",
    "stayfinder_project/wsgi.py",
    "stayfinder_project/asgi.py",
    "stayfinder_project/models.py"
]

for filename in files :
    print(filename)
    
    try:
        file = open(filename , "r")
        lines = file.readlines()
        print("Total Lines :" , len(lines))
        file.close()

    except FileNotFoundError:
        print("MISSING")
