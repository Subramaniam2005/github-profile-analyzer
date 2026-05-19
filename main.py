import requests

print("\n===== GitHub Profile Analyzer =====\n")

username = input("Enter GitHub Username: ")

url = f"https://api.github.com/users/{username}"

response = requests.get(url)

# Check if user exists
if response.status_code != 200:
    print("\nUser not found!")
    exit()

# Convert response to dictionary
data = response.json()

print("\n===== PROFILE DETAILS =====\n")

print(f"Name: {data.get('name')}")
print(f"Username: {data.get('login')}")
print(f"Bio: {data.get('bio')}")
print(f"Followers: {data.get('followers')}")
print(f"Following: {data.get('following')}")
print(f"Public Repositories: {data.get('public_repos')}")
print(f"Profile URL: {data.get('html_url')}")
print(f"Account Created: {data.get('created_at')}")

# Fetch repositories
repos_url = data.get("repos_url")

repos_response = requests.get(repos_url)

repos_data = repos_response.json()

print("\n===== REPOSITORIES =====\n")

languages = {}

for repo in repos_data:
    print(f"- {repo['name']}")

    language = repo["language"]

    if language:
        if language in languages:
            languages[language] += 1
        else:
            languages[language] = 1

print("\n===== MOST USED LANGUAGES =====\n")

for lang, count in languages.items():
    print(f"{lang}: {count} repositories")