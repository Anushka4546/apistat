from collections import defaultdict

def analyze_logs(logs):
    summary = defaultdict(lambda: {"hits": 0, "errors": 0, "total_time": 0})

    for log in logs:
        if not log:
            continue
        key = f"{log['method']} {log['endpoint']}"
        summary[key]["hits"] += 1
        summary[key]["total_time"] += log["latency"]
        if log["status"] >= 400:
            summary[key]["errors"] += 1

    results = []
    for endpoint, data in summary.items():
        avg_time = data["total_time"] / data["hits"]
        results.append({
            "endpoint": endpoint,
            "hits": data["hits"],
            "errors": data["errors"],
            "avg_time_ms": round(avg_time, 2)
        })

    return results