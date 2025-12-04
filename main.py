import requests

base_url = "https://pokeapi.co/api/v2/pokemon/"


def retrieve_pokemon(name):
    try:
        pokemon_info = requests.get(base_url + name)
        return pokemon_info.json()
    except TypeError:
        print("Something went wrong")


pokemon_name = input("Enter the name of the pokemon: ")
pokemon = retrieve_pokemon(pokemon_name)

print(f"Your pokemon is {pokemon['name']}")
print(f"{pokemon['name']} is {pokemon['height']} tall")
print(f"{pokemon['name']} weights {pokemon['weight']}")
print(f"{pokemon['name']} has {pokemon['id']} id")