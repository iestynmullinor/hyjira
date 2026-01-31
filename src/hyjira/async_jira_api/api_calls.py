from httpx import AsyncClient, Response
from hyjira.environment import JIRA

# here we're gonna have all the raw api calls, using the async httpx client since the Jira API is slow so we may as well have concurrency
# as mentioned by the docs, we shouldn't be instantiatiing multiple httpx.AsyncClient's to ensure we get the benefits of connection pooling
# One option is using a global client - but this may be difficult in our use case since we want to have a SYNCHRONOUS interface for our typer CLI to interact with
# I think what we're gonna do is take the client in as an argument for each of the api call functions, and at the function level these will be wrapped in an async with
# and passed to each of the API calls

# Another note to remember: was originally planning on using `trio` for concurrency instead of `asyncio`, but textual has built in support for asyncio so sticking with this for now

HEADERS: dict[str, str] = {
    "Authorization": f"Basic {JIRA.auth_string}",
    "Accept": "application/json",
}


async def get_issue_by_key(client: AsyncClient, issue_key: str) -> str:
    response: Response = await client.get(
        f"{JIRA.url}/rest/api/3/issue/{issue_key}", headers=HEADERS
    )

    return response.text
