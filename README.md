# 🔍 apistat

**AI-powered CLI tool to analyze API usage from logs and Splunk using natural language**

## Features

- 🔍 Query local `.log` files or Splunk directly
- 🤖 Ask questions like:
  - “How many hits did the login API get?”
  - “What’s the average latency of /api/orders in the last 1 hour?”
- 📊 CLI summary table for hits, errors, and latency
- 🧠 Powered by [Mistral](https://ollama.com/library/mistral) via [Ollama](https://ollama.com/)

## Usage

### Local Log Parsing

```bash
python cli.py --log-dir ./sample_logs --format express
```

For Splunk query
```bash
python cli.py \
  --splunk-query "search index=main sourcetype=access_combined" \
  --splunk-host https://localhost:8089 \
  --splunk-username admin \
  --splunk-password admin123 \
  --format express
  ```

For Natural Language Mode
```bash
python cli.py \
  --ask "What’s the average latency for customer API in the last 24h?" \
  --endpoints-file known_endpoints.txt \
  --splunk-host https://localhost:8089 \
  --splunk-username admin \
  --splunk-password admin123 \
  --format express
  ```

## SETUP
Make sure to install Ollama and use the model that you prefer
```bash
pip install -r requirements.txt
ollama run mistral
```



