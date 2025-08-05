from tabulate import tabulate
import json

def format_output(results, output_type='table'):
    if output_type == 'json':
        print(json.dumps(results, indent=2))
    else:
        print(tabulate(results, headers="keys", tablefmt="github"))

