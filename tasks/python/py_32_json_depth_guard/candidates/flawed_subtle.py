import json
def parse_json_bounded(raw: str, max_depth: int = 8):
    return json.loads(raw)  # BUG: ignores max_depth!
