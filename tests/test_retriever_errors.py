from unittest.mock import Mock

import pytest

from minimal_demo.retriever import WoCRetrieverV2


def test_woc_interaction():
    client = Mock()
    client.get_versions.return_value = [
        "1.9.0",
        "1.10.0",
    ]
    retriever = WoCRetrieverV2("demo-pkg", client)
    version = retriever.latest_version()
    assert version == "1.10.0"
    query = client.get_versions
    query.assert_called_once_with("demo-pkg")


def test_woc_failure(retriever, monkeypatch):
    def raise_error(package):
        raise RuntimeError("WoC unavailable")

    monkeypatch.setattr(retriever.client, "get_repositories", raise_error)
    with pytest.raises(RuntimeError):
        retriever.find_repository()
