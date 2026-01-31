import os
from dataclasses import dataclass
import base64

JIRA_URL: str = "JIRA_URL"
JIRA_TOKEN: str = "JIRA_TOKEN"
JIRA_EMAIL: str = "JIRA_EMAIL"


@dataclass
class Jira:
    url: str
    auth_string: str


def _read_env_var(varname: str) -> str:
    value: str | None = os.getenv(varname)
    if not value:
        raise EnvironmentError(f"Missing Environment Variable: {varname}")
    return value


def _construct_jira() -> Jira:
    """
    Only run the first time the module is imported, to set up the jira credentials
    """
    url: str = _read_env_var(JIRA_URL)
    email: str = _read_env_var(JIRA_EMAIL)
    token: str = _read_env_var(JIRA_TOKEN)

    encoded_auth: bytes = f"{email}:{token}".encode()
    base64_auth: str = base64.b64encode(encoded_auth).decode("utf-8")

    return Jira(url, base64_auth)


# containins jira info to actually be imported by other modules
JIRA: Jira = _construct_jira()
