import os

from dotenv import load_dotenv
from simple_salesforce import Salesforce

load_dotenv()

REQUIRED_VARS = ("SF_USERNAME", "SF_PASSWORD", "SF_SECURITY_TOKEN")


def get_sandbox_connection() -> Salesforce:
    """Log in to the Salesforce sandbox using credentials from the environment."""
    missing = [name for name in REQUIRED_VARS if not os.environ.get(name)]
    if missing:
        raise RuntimeError(
            f"Missing required environment variable(s): {', '.join(missing)}. "
            "Set them in your shell/session or in a local .env file (see .env.example)."
        )

    return Salesforce(
        username=os.environ["SF_USERNAME"],
        password=os.environ["SF_PASSWORD"],
        security_token=os.environ["SF_SECURITY_TOKEN"],
        domain=os.environ.get("SF_DOMAIN", "test"),
    )
