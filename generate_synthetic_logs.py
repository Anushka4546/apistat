import random
from datetime import datetime, timedelta

METHODS = ['GET', 'POST', 'PUT', 'DELETE']
STATUS_CODES = [200, 200, 200, 404, 500, 403, 301]  # Weighted toward 200
ENDPOINTS = [
    '/api/login',
    '/api/user/{id}',
    '/api/products',
    '/api/products/{id}',
    '/api/orders',
    '/api/orders/{id}/cancel',
    '/static/images/logo.png'
]
USER_AGENTS = [
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)',
    'curl/7.64.1',
    'PostmanRuntime/7.28.4'
]
REFERRERS = [
    '-',
    '"http://example.com"',
    '"https://google.com/search?q=api"'
]

def random_ip():
    return '.'.join(str(random.randint(1, 255)) for _ in range(4))

def random_endpoint():
    ep = random.choice(ENDPOINTS)
    return ep.replace("{id}", str(random.randint(1, 1000)))

def generate_log_line(ts):
    ip = random_ip()
    method = random.choice(METHODS)
    endpoint = random_endpoint()
    status = random.choice(STATUS_CODES)
    size = random.randint(100, 5000)
    ua = random.choice(USER_AGENTS)
    ref = random.choice(REFERRERS)

    line = f'{ip} - - [{ts}] "{method} {endpoint} HTTP/1.1" {status} {size} {ref} "{ua}"'
    return line

def generate_log_file(filename="synthetic_access.log", num_lines=1000, days_back=1):
    with open(filename, 'w') as f:
        for _ in range(num_lines):
            # Random time in the past `days_back` days
            delta = timedelta(seconds=random.randint(0, days_back * 24 * 60 * 60))
            ts = (datetime.utcnow() - delta).strftime('%d/%b/%Y:%H:%M:%S +0000')
            log_line = generate_log_line(ts)
            f.write(log_line + "\n")
    print(f"✅ Generated {num_lines} logs in {filename}")

if __name__ == "__main__":
    generate_log_file()
