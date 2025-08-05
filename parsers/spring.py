import re

def parse_spring_log(line):
    pattern = r'(GET|POST|PUT|DELETE) (/[\w/{}-]*) (\d{3}) (\d+)ms'
    match = re.search(pattern, line)
    if match: 
        return {
            "method": match.group(1),
            "endpoint": normalize_path(match.group(2)),
            "status": int(match.group(3)),
            "latency": int(match.group(4))
        }
    return None

def normalize_path(path):
    return re.sub(r'/\d+', '/{id}', path)