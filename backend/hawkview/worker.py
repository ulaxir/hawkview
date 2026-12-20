from hawkview.check import check
from hawkview.db import save

URLS = (
    "https://ulaxir.github.io",
    "https://ulaxir.github.io/does-not-exist",
    "https://this-domain-does-not-exist.invalid",
)

for url in URLS:
    save(check(url))