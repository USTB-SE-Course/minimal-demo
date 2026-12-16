from .versions import select_latest_version


class WoCRetrieverV2:
    def __init__(self, package, client):
        self.package = package
        self.client = client

    def latest_version(self):
        versions = self.client.get_versions(self.package)
        return select_latest_version(versions)

    def find_repository(self):
        repos = self.client.get_repositories(self.package)
        return repos[0] if repos else None
