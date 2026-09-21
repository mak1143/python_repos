import requests

from plotly.graph_objs import Bar
from plotly import offline

url = "https://api.github.com/search/repositories?q=language:python&sort=stars"


headers = {"Accept": "application/vnd.github.v3+json"}
r = requests.get(url, headers=headers)
print(f"status code: {r.status_code}")
# store api response in a variable
# Process results.
response_dict = r.json()
print(response_dict.keys())
print(f"Total repositories: {response_dict['total_count']}")

# Explore information about the repositories.
repo_dicts = response_dict["items"]

repo_names, stars = [], []
print("\nSelected information about first repository:")
for repo_dict in repo_dicts:
    repo_names.append(repo_dicts["name"])
    stars.append(repo_dicts["stargazers_count"])

    # Make visualization.
    data = [
        {
            "type": "bar",
            "x": repo_names,
            "y": stars,
        }
    ]
    my_layout = {
        "title": "Most-Starred Python Projects on Github",
        "xaxis": {"title": "Repository"},
        "yaxis": {"title": "stars"},
    }
    fig = {"data": data, "layout": my_layout}

    offline.plot(fig, filename="APIs.html")
