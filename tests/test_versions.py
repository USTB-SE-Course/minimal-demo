import pytest

from minimal_demo.versions import classify_version, select_latest_version


def test_select_latest_version():
    versions = ["1.9.0", "1.10.0"]
    assert select_latest_version(versions) == "1.10.0"


def test_empty_version_list():
    with pytest.raises(ValueError):
        select_latest_version([])


@pytest.mark.parametrize(
    "versions, expected",
    [
        (["1.9.0", "1.10.0"], "1.10.0"),
        (["2.0.0", "1.0.0"], "2.0.0"),
        (["1.0.0"], "1.0.0"),
        (["1.9.0", "2.0rc1"], "2.0rc1"),
    ],
)
def test_select_latest_version_cases(versions, expected):
    assert select_latest_version(versions) == expected


def test_prerelease():
    assert classify_version("2.0rc1") == "prerelease"
    # assert classify_version("2.0") == "stable"
