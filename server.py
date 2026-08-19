import httpx
from fastmcp import FastMCP

mcp = FastMCP(
    name="search-to-learn-mcp",
    instructions=(
        "A learning resource finder. "
        "Given a keyword or technology, it searches GitHub for relevant repositories, "
    ),
)

GITHUB_API = "https://api.github.com"
HEADERS = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
}


def _format_repo(repo: dict) -> dict:
    """Extract the useful fields from a GitHub repo object."""
    return {
        "name": repo.get("full_name", ""),
        "description": repo.get("description") or "No description provided.",
        "url": repo.get("html_url", ""),
        "stars": repo.get("stargazers_count", 0),
        "language": repo.get("language") or "Unknown",
        "last_updated": repo.get("updated_at", "")[:10],  # YYYY-MM-DD
        "topics": repo.get("topics", []),
    }


@mcp.tool()
def search_repos(keyword: str, max_results: int = 5) -> list[dict] | str:
    """Search GitHub repositories by keyword.

    Args:
        keyword (str): The technology or topic to search for (e.g. 'fastapi', 'transformer').
        max_results (int): Number of results to return. Default is 5, max is 10.

    Returns:
        A list of repositories sorted by stars, each with name, description,
        URL, star count, language, last update date, and topics.
    """
    max_results = min(max_results, 10)
    params = {
        "q": keyword,
        "sort": "stars",
        "order": "desc",
        "per_page": max_results,
    }
    try:
        with httpx.Client(headers=HEADERS, timeout=10) as client:
            response = client.get(f"{GITHUB_API}/search/repositories", params=params)
            response.raise_for_status()
            items = response.json().get("items", [])
            if not items:
                return f"No repositories found for '{keyword}'."
            return [_format_repo(r) for r in items]
    except httpx.HTTPStatusError as e:
        return f"GitHub API error: {e.response.status_code}"
    except httpx.RequestError as e:
        return f"Network error: {str(e)}"


@mcp.tool()
def search_awesome_lists(keyword: str, max_results: int = 5) -> list[dict] | str:
    """Search for 'awesome-{keyword}' curated learning lists on GitHub.

    Awesome lists are community-maintained collections of the best resources,
    tutorials, tools, and libraries for a given technology.

    Args:
        keyword (str): The technology or topic (e.g. 'python', 'mcp', 'llm').
        max_results (int): Number of results to return. Default is 5.

    Returns:
        A list of awesome-list repositories sorted by stars.
    """
    max_results = min(max_results, 10)
    query = f"awesome {keyword} in:name,description"
    params = {
        "q": query,
        "sort": "stars",
        "order": "desc",
        "per_page": max_results,
    }
    try:
        with httpx.Client(headers=HEADERS, timeout=10) as client:
            response = client.get(f"{GITHUB_API}/search/repositories", params=params)
            response.raise_for_status()
            items = response.json().get("items", [])
            if not items:
                return f"No awesome lists found for '{keyword}'."
            return [_format_repo(r) for r in items]
    except httpx.HTTPStatusError as e:
        return f"GitHub API error: {e.response.status_code}"
    except httpx.RequestError as e:
        return f"Network error: {str(e)}"


@mcp.tool()
def search_beginner_repos(keyword: str, max_results: int = 5) -> list[dict] | str:
    """Search GitHub for beginner-friendly repositories on a topic.

    Filters for repos tagged with 'beginner-friendly', 'tutorials', or
    'learning' topics — ideal if you are just starting with a technology.

    Args:
        keyword (str): The technology or topic to search for.
        max_results (int): Number of results to return. Default is 5.

    Returns:
        A list of beginner-friendly repositories sorted by stars.
    """
    max_results = min(max_results, 10)
    query = f"{keyword} topic:beginner-friendly OR topic:tutorial OR topic:learning"
    params = {
        "q": query,
        "sort": "stars",
        "order": "desc",
        "per_page": max_results,
    }
    try:
        with httpx.Client(headers=HEADERS, timeout=10) as client:
            response = client.get(f"{GITHUB_API}/search/repositories", params=params)
            response.raise_for_status()
            items = response.json().get("items", [])
            if not items:
                return f"No beginner-friendly repos found for '{keyword}'."
            return [_format_repo(r) for r in items]
    except httpx.HTTPStatusError as e:
        return f"GitHub API error: {e.response.status_code}"
    except httpx.RequestError as e:
        return f"Network error: {str(e)}"


@mcp.tool()
def get_repo_readme_summary(owner: str, repo: str) -> str:
    """Fetch the first section of a GitHub repository's README.

    Use this after finding a repo with search_repos or search_awesome_lists
    to quickly preview what it contains before deciding to clone it.

    Args:
        owner (str): The GitHub username or organization (e.g. 'tiangolo').
        repo (str): The repository name (e.g. 'fastapi').

    Returns:
        The first 800 characters of the README, or an error message.
    """
    try:
        with httpx.Client(headers=HEADERS, timeout=10) as client:
            response = client.get(f"{GITHUB_API}/repos/{owner}/{repo}/readme")
            response.raise_for_status()
            data = response.json()
            import base64
            content = base64.b64decode(data["content"]).decode("utf-8", errors="replace")
            # Return just the first meaningful section
            lines = [line for line in content.splitlines() if line.strip()]
            preview = "\n".join(lines[:20])
            return preview[:800] + ("..." if len(preview) > 800 else "")
    except httpx.HTTPStatusError as e:
        if e.response.status_code == 404:
            return f"No README found for {owner}/{repo}."
        return f"GitHub API error: {e.response.status_code}"
    except httpx.RequestError as e:
        return f"Network error: {str(e)}"


if __name__ == "__main__":
    mcp.run(transport="http",host="localhost", port=8004)
   #  # STDIO by default — compatible with Claude Desktop and any MCP client