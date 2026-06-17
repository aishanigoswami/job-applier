import json
import requests


def load_sources():
    with open("data/sources.json", "r") as file:
        data = json.load(file)
    return data["sources"]


def fetch_source(source):
    response = requests.get(source["url"])
    response.raise_for_status()
    return response.text


def main():
    sources = load_sources()

    for source in sources:
        print(f"\nChecking: {source['name']}")
        content = fetch_source(source)
        print(f"Downloaded {len(content)} characters")


if __name__ == "__main__":
    main()