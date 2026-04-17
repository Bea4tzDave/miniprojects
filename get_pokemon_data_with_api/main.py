import requests

def main():
    base_url = "https://pokeapi.co/api/v2/"

    # Change this variable (pokemon_name) to get data for a different pokemons
    pokemon_name: str = "Pikachu"


    def get_pokemon_info(dictionary: dict):
        print(f"Name: {dictionary['name']}")
        print(f"Height: {dictionary['height']}")
        print(f"Weight: {dictionary['weight']}")
        print(f"Ability: {dictionary['abilities'][1]['ability']['name']}")

    def get_pokemon_data(name):
        url = f"https://pokeapi.co/api/v2/pokemon/{name.lower()}"

        try:
            response = requests.get(url, timeout=5)

            if response.status_code == 200:
                return get_pokemon_info(response.json())
            elif response.status_code == 404:
                return "Error: Pokemon not found", 404
            else:
                return "Error, API error", response.status_code

        except requests.exceptions.ConnectionError:
            return f"Network error: check your internet connection"

        except requests.exceptions.Timeout:
            return f"Request timed out (slow or unstable network)"

        except requests.exceptions.RequestException as e:
            # fallback for anything unexpected
            return f"Unexpected error: {str(e)}"
        except Exception as e:
            return f"Unexpected error: {str(e)}"

    print(get_pokemon_data(pokemon_name))




if __name__ == "__main__":
    main()
