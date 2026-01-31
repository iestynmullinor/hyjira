import os
from dataclasses import dataclass

JIRA_URL: str = "JIRA_URL"
JIRA_TOKEN: str = "JIRA_TOKEN"

@dataclass
class Jira:
    url: str
    token: str

def _read_env_var(varname: str) -> str:
    value: str | None = os.getenv(varname)
    if not value:
        raise EnvironmentError(f"Missing Environment Variable: {varname}")
    return value

def _construct_jira() -> Jira:
    """
    Only run the first time the module is imported, to set up the jira credentials
    """

    return Jira(_read_env_var(JIRA_URL), _read_env_var(JIRA_TOKEN))

# containins jira info to actually be imported by other modules
JIRA: Jira = _construct_jira()
