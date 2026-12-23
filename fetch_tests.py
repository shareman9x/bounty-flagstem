import os
import requests
from pathlib import Path

pat = os.getenv('GITHUB_PAT_TOKEN')
headers = {'Authorization': f'Bearer {pat}'} if pat else {}

# Create tests directory
os.makedirs('tests', exist_ok=True)
os.makedirs('bounties/value-choices', exist_ok=True)

# Fetch original test_parser.py
url = 'https://raw.githubusercontent.com/dmarzzz/bounty-flagstem/main/tests/test_parser.py'
r = requests.get(url, headers=headers, timeout=10)
if r.status_code == 200:
    Path('tests/test_parser.py').write_text(r.text)
    print('Fetched tests/test_parser.py')

# Fetch check.py (root)
url = 'https://raw.githubusercontent.com/dmarzzz/bounty-flagstem/main/check.py'
r = requests.get(url, headers=headers, timeout=10)
if r.status_code == 200:
    Path('check.py').write_text(r.text)
    print('Fetched check.py')

# Fetch value-choices check.yml
url = 'https://raw.githubusercontent.com/dmarzzz/bounty-flagstem/main/bounties/value-choices/check.yml'
r = requests.get(url, headers=headers, timeout=10)
if r.status_code == 200:
    Path('bounties/value-choices/check.yml').write_text(r.text)
    print('Fetched bounties/value-choices/check.yml')

print('Done')