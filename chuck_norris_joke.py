import requests

def get_chuck_norris_joke():
    url = "https://api.chucknorris.io/jokes/random"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()
        joke = data["value"]

        print(joke)

    except requests.exceptions.RequestException as e:
        print(f"Error while fetching joke: {e}")
    except KeyError:
        print("Joke text was not found in the API response.")


if __name__ == "__main__":
    get_chuck_norris_joke()
