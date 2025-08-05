import re

def parse_express_log(line):
    print(line)
    pattern = r'"(GET|POST|PUT|DELETE|PATCH) ([^ ]+) HTTP/[\d.]+" (\d{3}) (\d+|-)'
    match = re.search(pattern, line)
    print(match)
    if match:
        return {
            "method": match.group(1),
            "endpoint": normalize_path(match.group(2)),
            "status": int(match.group(3)),
            "latency": 0
        }
    return None

def normalize_path(path):
    return re.sub(r'/\d+', '/{id}', path)