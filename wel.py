with open ('sample.txt') as file:
    contents = file.read()

    print(contents)

with open("secrets.txt") as file:
    secrets = file.read()

    print(secrets)