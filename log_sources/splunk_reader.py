import requests
import time

def fetch_splunk_logs(host, query, token=None, username=None, password=None):
    headers = {
        "Content-Type": "application/x-www-form-urlencoded"
    }

    auth = None
    if token:
        headers["Authorization"] = f"Bearer {token}"
    elif username and password:
        auth = (username, password)
    else:
        raise Exception("Provide either Splunk token or username/password")
    
    # 1. Create search job
    search_url = f"{host}/services/search/jobs"
    data = {"search": f"search {query}", "output_mode": "json"}

    response = requests.post(search_url, headers=headers, data=data, auth=auth, verify=False)
    response.raise_for_status()
    sid = response.json()['sid']
    print(f"🔍 Splunk Job Created: {sid}")

    # 2. Poll job status
    while True:
        status_url = f"{host}/services/search/jobs/{sid}"
        status_resp = requests.get(status_url, headers=headers, params={"output_mode": "json"}, auth=auth, verify=False)
        content = status_resp.json()
        state = content["entry"][0]["content"]["dispatchState"]
        if state == "DONE":
            break
        print("⏳ Waiting for job to complete...")
        time.sleep(2)
        print("⏳ Waiting for Splunk job to finish...")

    # 3. Fetch results
    results_url = f"{host}/services/search/jobs/{sid}/results"
    results_resp = requests.get(results_url, headers=headers, params={"output_mode": "json"}, auth = auth, verify=False)
    results_resp.raise_for_status()

    events = []
    for result in results_resp.json().get('results', []):
        raw = result.get("_raw")
        if raw:
            events.append(raw)
    return events