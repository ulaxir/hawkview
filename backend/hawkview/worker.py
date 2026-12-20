from hawkview.check import check
from hawkview.db import save
import time
import psycopg

URLS = (
    "https://ulaxir.github.io",
    "https://ulaxir.github.io/does-not-exist",
    "https://this-domain-does-not-exist.invalid",
)

while True:
    for url in URLS:
        result = check(url)
        try:
            save(result)
        except psycopg.OperationalError as e:
            print(f"Error saving result for {result.url}: {e}")
        print(f"{result.url} up={result.is_up} {result.status_code}")
    time.sleep(60)  # Wait 1 minute before checking again