def test_find_repository(retriever):
    assert retriever.find_repository() == "example/repo"


def test_latest_version(retriever):
    assert retriever.latest_version() == "1.10.0"


def test_stub_repository(retriever, monkeypatch):
    monkeypatch.setattr(
        retriever.client, "get_repositories", lambda pakcage: ["mocked/repo"]
    )
    assert retriever.find_repository() == "mocked/repo"


def test_empty_repository(retriever, monkeypatch):
    monkeypatch.setattr(retriever.client, "get_repositories", lambda pakcage: [])
    assert retriever.find_repository() is None
