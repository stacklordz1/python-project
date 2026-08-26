import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("TMDB_API_KEY")

BASE_URL = "https://api.themoviedb.org/3"


def search_movie(movie_name):
    url = f"{BASE_URL}/search/movie"

    params = {
        "api_key": api_key,
        "query": movie_name
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=5
        )
        response.raise_for_status()

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)
        return None

    data = response.json()

    if not data["results"]:
        return None

    return data["results"][:20]


def get_genres():
    url = f"{BASE_URL}/genre/movie/list"

    params = {
        "api_key": api_key
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=5
        )
        response.raise_for_status()

    except requests.exceptions.RequestException as error:
        print("Could not get genres:", error)
        return []

    return response.json()["genres"]


def get_genre_names(genre_ids, genres):
    genre_names = []

    for genre_id in genre_ids:
        for genre in genres:
            if genre["id"] == genre_id:
                genre_names.append(genre["name"])

    return genre_names


genres = get_genres()

while True:

    movie_name = input("\nEnter movie: ").strip()

    if not movie_name:
        print("Please enter a movie name.")
        continue

    movies = search_movie(movie_name)

    if not movies:
        print("Movie not found.")
        continue

    print("\n====================")
    print("SEARCH RESULTS")
    print("====================")

    for index, movie in enumerate(movies, start=1):
        title = movie["title"]
        release_date = movie.get("release_date") or "Unknown"
        rating = movie.get("vote_average", "N/A")

        print(f"{index}. {title}")
        print(f"   Release date: {release_date}")
        print(f"   Rating: {rating}")
        print()

    try:
        choice = int(
            input(f"Choose a movie (1-{len(movies)}): ")
        )

        if choice < 1 or choice > len(movies):
            print("Invalid choice.")
            continue

    except ValueError:
        print("Please enter a number.")
        continue

    selected_movie = movies[choice - 1]

    genre_names = get_genre_names(
        selected_movie.get("genre_ids", []),
        genres
    )

    print("\n====================")
    print("MOVIE DETAILS")
    print("====================")

    print("Title:", selected_movie["title"])

    print(
        "Overview:",
        selected_movie.get("overview") or "No overview available."
    )

    print(
        "Release date:",
        selected_movie.get("release_date") or "Unknown"
    )

    print(
        "Rating:",
        selected_movie.get("vote_average", "N/A")
    )

    if genre_names:
        print("Genres:", ", ".join(genre_names))
    else:
        print("Genres: Unknown")

    poster_path = selected_movie.get("poster_path")

    if poster_path:
        poster_url = f"https://image.tmdb.org/t/p/w500{poster_path}"
        print("Poster:", poster_url)
    else:
        print("Poster: Not available")

    answer = input("\nSearch another movie? (y/n): ").lower()

    if answer == "n":
        print("Goodbye!")
        break