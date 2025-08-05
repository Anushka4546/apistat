import argparse
from log_sources.file_reader import read_local_logs
from log_sources.splunk_reader import fetch_splunk_logs
from parsers.spring import parse_spring_log
from parsers.express import parse_express_log
from analyzer import analyze_logs
from output_formatter import format_output
from ai_query import generate_splunk_query

def main():
    parser = argparse.ArgumentParser(description="📊 Apistat - API usage analyzer CLI")

    parser.add_argument('--log-dir', type=str, help='Directory containing log files')
    parser.add_argument('--splunk-query', type=str, help='Splunk search query')
    parser.add_argument('--splunk-token', type=str, help='Splunk auth token')
    parser.add_argument('--splunk-username', type=str, help='Splunk username')
    parser.add_argument('--splunk-password', type=str, help='Splunk password')
    parser.add_argument('--splunk-host', type=str, help='Splunk host URL')
    parser.add_argument('--format', type=str, default='spring', help='Log format: spring, express')
    parser.add_argument('--output', type=str, default='table', help='Output format: table or json')
    parser.add_argument('--ask', type=str, help="Ask a question about your APIs in natural language")
    parser.add_argument('--endpoints-file', type=str, help="File listing known API endpoints")

    args = parser.parse_args()

    if args.ask:
        with open(args.endpoints_file, 'r') as f:
            endpoints = [line.strip() for line in f.readlines()]

        splunk_query = generate_splunk_query(args.ask, endpoints)

        if not splunk_query.startswith("search"):
            print("❌ Mistral did not return a valid Splunk query.")
            return

        args.splunk_query = splunk_query

    if args.log_dir:
        logs = read_local_logs(args.log_dir)
    elif args.splunk_query:
        logs = fetch_splunk_logs(args.splunk_host, args.splunk_query, token = args.splunk_token, username = args.splunk_username, password = args.splunk_password)
        print(f"✅ Retrieved {len(logs)} log lines from Splunk")
    else:
        print("❌ Provide either --log-dir or --splunk-query")
        return
    
    log_parser = get_parser(args.format)
    parsed_logs = [log_parser(line) for line in logs if line.strip()]
    summary = analyze_logs(parsed_logs)

    format_output(summary, output_type=args.output)

def get_parser(fmt):
    return parse_spring_log if fmt == 'spring' else parse_express_log

if __name__ == "__main__":
    main()