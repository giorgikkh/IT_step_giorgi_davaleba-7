people = [
    ('Kelly', 'Simpson', 26),
    ('Erika', 'Stephens', 24),
    ('Cheryl', 'Dunn', 30),
    ('Amy', 'Larsen', 49),
    ('Christine', 'Gordon', 23),
    ('Monica', 'Huff', 38),
    ('David', 'Nixon', 36),
    ('Cindy', 'Escobar', 41),
    ('Cindy', 'White', 33),
    ('Joel', 'Hall', 43),
    ('Steven', 'Winters', 28),
    ('Alex', 'Cole', 68),
    ('Alex', 'Smith', 32),
    ('Alex', 'White', 42),
    ('Brittany', 'Thompson', 18),
    ('Ernest', 'Young', 43),
    ('Traci', 'Wells', 38),
    ('Andrew', 'Flores', 61),
    ('Christopher', 'Lewis', 29),
    ('Kevin', 'Willis', 57),
    ('Kayla', 'Lucas', 28),
    ('Michelle', 'Rush', 43),
    ('Thomas', 'Mason', 37)
]

while True:
    first_name = input("შეიყვანეთ საახელი: ").strip().lower()
    if first_name == "stop":
        break

    matches = [p for p in people if p[0].lower() == first_name]
    if not matches:
        print("სახელი არ არის სიაში.")
        continue

    last_name = input("შეიყვანეთ გვარი: ").strip().lower()
    if last_name == "stop":
        break

    for first, last, age in matches:
        if last.lower() == last_name:
            print(f"ასაკი: {age}")
            break
    else:
        print("გვარი არ არის სიაში.")