import json
import os
import subprocess
import sys

import pytest

import dad_tool


def test_random_address():
    address = dad_tool.random_address("US_UT")

    assert address["state"] == "UT"


def test_list_addresses():
    addresses = dad_tool.list_addresses("US_UT")

    assert len(addresses) == 100
    assert addresses[0]["state"] == "UT"


def test_list_addresses_non_utf8_locale():
    env = {**os.environ, "LC_ALL": "C", "PYTHONUTF8": "0", "PYTHONCOERCECLOCALE": "0"}
    result = subprocess.run(
        [
            sys.executable,
            "-c",
            "import json, dad_tool; print(json.dumps(dad_tool.list_addresses('EU_ES')))",
        ],
        env=env,
        capture_output=True,
        text=True,
        check=True,
    )

    assert json.loads(result.stdout) == dad_tool.list_addresses("EU_ES")


def test_bad_data():
    with pytest.raises(KeyError) as error:
        _ = dad_tool.random_address("BAD_DATA")

    assert "'BAD_DATA'" == str(error.value)


def test_list_iso_country_codes():
    iso_data = dad_tool.list_iso_country_codes()

    assert len(iso_data) == 249
    assert {
        "country": "United States of America",
        "alpha_2_code": "US",
        "alpha_3_code": "USA",
    } in iso_data
    assert all(set(country) == {"country", "alpha_2_code", "alpha_3_code"} for country in iso_data)
