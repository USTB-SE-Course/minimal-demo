from packaging.version import Version


def select_latest_version(versions: list[str]):
    return max(versions, key=Version)


def classify_version(version):
    kind = "stable"
    if Version(version).is_prerelease:
        kind = "prerelease"
    return kind
