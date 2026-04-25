import os
import re

# Patterns
INBOUND_ANY = r'@Body\(\)\s+\w+\s*:\s*any'
OUTBOUND_RAW = r':\s*Promise<(?!.*Dto)[A-Z]\w+>' # Finds returns that aren't DTOs

def scan_full_api(directory):
    issues = {"inbound": [], "outbound": []}
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith('.controller.ts'):
                path = os.path.join(root, file)
                with open(path, 'r') as f:
                    content = f.read()
                    if re.search(INBOUND_ANY, content):
                        issues["inbound"].append(path)
                    if re.search(OUTBOUND_RAW, content):
                        issues["outbound"].append(path)
    return issues

if __name__ == "__main__":
    results = scan_full_api('./src')
    print(f"REPORT: {results}")