import requests

BASE_URL = "https://api.github.com"


def get_github_user(username):
    try:
        url = f"{BASE_URL}/users/{username}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException:
        print(" User not found.")
        return None


def get_repos(username):
    try:
        url = f"{BASE_URL}/users/{username}/repos"

        params = {
            "per_page": 100,
            "page": 1
        }

        response = requests.get(
            url,
            params=params,
            timeout=5
        )

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException:
        print(" Could not get repositories.")
        return None


def analyze_repos(repos):
    total_repos = len(repos)

    total_stars = 0
    total_forks = 0

    languages = {}

    for repo in repos:
        total_stars += repo["stargazers_count"]
        total_forks += repo["forks_count"]

        language = repo.get("language")

        if language:
            if language in languages:
                languages[language] += 1
            else:
                languages[language] = 1

    if total_repos > 0:
        average_stars = total_stars / total_repos
    else:
        average_stars = 0

    if repos:
        most_starred = max(
            repos,
            key=lambda repo: repo["stargazers_count"]
        )
    else:
        most_starred = None

    if languages:
        most_used_language = max(
            languages,
            key=languages.get
        )
    else:
        most_used_language = "Unknown"

    return {
        "total_repos": total_repos,
        "total_stars": total_stars,
        "total_forks": total_forks,
        "average_stars": average_stars,
        "most_starred": most_starred,
        "most_used_language": most_used_language,
        "languages": languages
    }


def display_user(user):
    print("\n" + "=" * 40)
    print("          GITHUB PROFILE")
    print("=" * 40)

    print("Username:", user["login"])
    print("Name:", user.get("name") or "Not available")
    print("Bio:", user.get("bio") or "No bio")
    print("Followers:", user["followers"])
    print("Following:", user["following"])
    print("Public repos:", user["public_repos"])
    print("Profile:", user["html_url"])


def display_stats(stats):
    print("\n" + "=" * 40)
    print("          REPOSITORY STATS")
    print("=" * 40)

    print("Total repositories:", stats["total_repos"])
    print("Total stars:", stats["total_stars"])
    print("Average stars:", round(stats["average_stars"], 2))
    print("Total forks:", stats["total_forks"])
    print("Most used language:", stats["most_used_language"])

    most_starred = stats["most_starred"]

    if most_starred:
        print("\n Most starred repository:")
        print("Name:", most_starred["name"])
        print("Stars:", most_starred["stargazers_count"])
        print("URL:", most_starred["html_url"])


def display_repos(repos):
    print("\n" + "=" * 40)
    print("          REPOSITORIES")
    print("=" * 40)

    if not repos:
        print("No public repositories.")
        return

    for index, repo in enumerate(repos, start=1):
        print(f"\n{index}. {repo['name']}")
        print("   Description:", repo.get("description") or "No description")
        print("   Language:", repo.get("language") or "Unknown")
        print("   Stars:", repo["stargazers_count"])
        print("   Forks:", repo["forks_count"])
        print("   URL:", repo["html_url"])


def analyze_username(username):
    user = get_github_user(username)

    if user is None:
        return

    repos = get_repos(username)

    if repos is None:
        return

    stats = analyze_repos(repos)

    display_user(user)
    display_stats(stats)
    display_repos(repos)


def main():
    print("=" * 40)
    print("       GITHUB ANALYZER")
    print("=" * 40)

    while True:
        username = input("\nGitHub username: ").strip()

        if not username:
            print("Please enter a username.")
            continue

        analyze_username(username)

        print("\n" + "=" * 40)

        answer = input("Search another username? (y/n): ").strip().lower()

        if answer != "y":
            print("\nGoodbye 👋")
            break


main()