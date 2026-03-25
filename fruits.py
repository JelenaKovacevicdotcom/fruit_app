def get_fruits():
    return ["apple", "banana"]
fruits = get_fruits()
def add_fruit(fruits, new_fruit):
    if type(new_fruit) != str:
        raise TypeError("new_fruit must be a string")
    elif new_fruit == "":
        raise ValueError("new_fruit cannot be an empty string")
    elif new_fruit in fruits:
        return fruits
    else:
        new_list = fruits.copy()
        new_list.append(new_fruit)
        return new_list
    
def remove_fruit(fruits, fruit_to_remove):
    if type(fruit_to_remove) != str:
        raise TypeError("fruit_to_remove must be a string")
    if fruit_to_remove not in fruits:
        return fruits
    else:
        new_list = fruits.copy()
        new_list.remove(fruit_to_remove)
        return new_list

def find_fruit(fruits, name):
    if name.upper() in fruits.upper():
        return True
    else:
        return False

def sorted_fruits(fruits):
    return sorted(fruits)

def les_frukt_fra_fil(filnavn):
    try:
        with open(filnavn, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        return []
    frukt_liste = [line.strip() for line in lines]
    unique = []
    seen = set()
    for frukt in frukt_liste:
        key = frukt.lower()
        if key not in seen:
            seen.add(key)
            unique.append(frukt) # keep original
    return unique

def valider_navn(frukt):
    if not isinstance(frukt, str):
        raise TypeError("Frukt navn må være en streng")
    if frukt.strip() == "":
        raise ValueError("Frukt navn kan ikke være tomt")
    if not frukt.replace(" ", "").isalpha():
        raise ValueError("Frukt navn må kun inneholde bokstaver")
    return True

if __name__ == "__main__":
    fruits = get_fruits()

    print(add_fruit(fruits, "orange"))
    print(remove_fruit(fruits, "apple"))
    print(find_fruit(fruits, "banana"))