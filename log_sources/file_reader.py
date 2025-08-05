import os

def read_local_logs(directory):
    lines = []
    for filename in os.listdir(directory):
        if filename.endswith('.log'):
            with open(os.path.join(directory, filename)) as f:
                lines.extend(f.readlines())
    return lines