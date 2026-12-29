import json
import os
import subprocess
import sys

import pytest

import dad_tool


def test_random_address():
    address = dad_tool.random_address("US_UT")

    assert address["state"] == "UT"
    assert address in dad_tool.list_addresses("US_UT")


def test_list_addresses():
    addresses = dad_tool.list_addresses("US_UT")

    assert len(addresses) == 100
    assert {address["state"] for address in addresses} == {"UT"}

    countries = {
        "AU_VT": "AU",
        "CA_BC": "CA",
        "CN_BJ": "CN",
        "CN_HK": "CN",
        "EU_DE": "DE",
        "EU_ES": "ES",
        "EU_FR": "FR",
        "EU_UK": "UK",
        "MX_MX": "MX",
        "US_AZ": "US",
        "US_CA": "US",
        "US_ID": "US",
        "US_KS": "US",
        "US_NV": "US",
        "US_NY": "US",
        "US_OR": "US",
        "US_TX": "US",
        "US_UT": "US",
        "US_WA": "US",
    }
    for address_tag, country in countries.items():
        addresses = dad_tool.list_addresses(address_tag.lower())

        assert addresses, address_tag
        assert {address["country"] for address in addresses} == {country}, address_tag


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

    assert str(error.value) == "'BAD_DATA'"

    with pytest.raises(KeyError) as error:
        _ = dad_tool.list_addresses("BAD_DATA")

    assert str(error.value) == "'BAD_DATA'"


def test_list_iso_country_codes():
    iso_data = dad_tool.list_iso_country_codes()

    assert len(iso_data) == 249
    assert {
        "country": "United States of America",
        "alpha_2_code": "US",
        "alpha_3_code": "USA",
    } in iso_data
    assert all(set(country) == {"country", "alpha_2_code", "alpha_3_code"} for country in iso_data)
