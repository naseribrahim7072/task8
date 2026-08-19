def generate_password():
    import random
    import string

    length = int(input("Enter password length: "))

    characters = string.ascii_letters + string.digits + string.punctuation

    passw = ""

    for i in range(length):
        passw = passw + random.choice(characters)

    print(passw)

generate_password()