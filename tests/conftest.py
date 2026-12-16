import pytest

from minimal_demo.retriever import WoCRetrieverV2


class FakeWoCClient:
    def get_versions(self, package):
        return ["1.9.0", "1.10.0"]

    def get_repositories(self, package):
        return ["example/repo"]


@pytest.fixture
def retriever():
    client = FakeWoCClient()
    return WoCRetrieverV2("demo-pkg", client)
