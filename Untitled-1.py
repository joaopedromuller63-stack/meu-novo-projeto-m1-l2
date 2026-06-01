user = int(input("quantos caracteres você presisa"))

password = ""

for i in range(user):
    password += random.choice(elements)
