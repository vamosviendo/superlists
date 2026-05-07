import os

import pytest

from tests.functional.base import MiFirefox


@pytest.fixture(scope="session")
def live_server_url(live_server):
    if test_server := os.environ.get("TEST_SERVER"):
        return "http://" + test_server
    return live_server.url


@pytest.fixture(scope="session")
def browser(live_server_url):
    driver = MiFirefox(live_server_url)
    # driver.delete_all_cookies()
    yield driver
    driver.close()
