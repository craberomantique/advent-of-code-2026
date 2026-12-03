with open('./inputs/inputs_d01.txt') as file:
    content = file.read().splitlines()

valeur = [int(line) for line in content]
unique = set(valeur)

