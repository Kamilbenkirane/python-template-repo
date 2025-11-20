import os
from unittest import mock

from python_template_repo.credentials import Credentials


def test_credentials_load_env() -> None:
    """Test loading credentials from environment variables."""
    with mock.patch.dict(os.environ, {"PYTHON_TEMPLATE_REPO_API_KEY": "test-key"}):
        # Reload credentials or instantiate new one
        creds = Credentials.model_validate({})
        assert creds.api_key is not None
        assert creds.api_key.get_secret_value() == "test-key"


def test_credentials_default_none() -> None:
    """Test credentials default to None if not set."""
    # Ensure env var is not set for this test
    with mock.patch.dict(os.environ, {}, clear=True):
        creds = Credentials.model_validate({})
        assert creds.api_key is None
