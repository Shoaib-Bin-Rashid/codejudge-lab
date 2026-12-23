def compare_semver(a: str, b: str) -> int:
    pa = [int(x) for x in a.split("-")[0].split("+")[0].split(".")]
    pb = [int(x) for x in b.split("-")[0].split("+")[0].split(".")]
    return -1 if pa < pb else (1 if pa > pb else 0)  # BUG: ignores prerelease & leading zero!
