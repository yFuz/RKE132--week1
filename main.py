# Ignob teksti kui on hastag sees

# Algus
# Küsi kasutajalt eesnimi
# Salvesta väärtus muutujasse first_name
# väljastab tervitust: "Hello, <eesnimi>!"
# lõpp


first_name = input("Enter your first name:")
#print("Hello, " + first_name + "!")

#f-string
#print(f"Hello, {first_name}!")

#tehke nii, et program küsiks kasutajalt mitte ainult eesnime, vaid ka perekonnanime ning tervitaks teda nime ja perekonnanimega
# Algus
# Küsi kasutajalt eesnime ja perekonnanime
# Salvesta väärtused muutujatesse first_name ja last_name
# väljastab tervitus: "Hello, <eesnimi> <perekonnanimi>!"
# lõpp

last_name = input("Enter your last name:")
print(f"Hello, {first_name} {last_name}!")

