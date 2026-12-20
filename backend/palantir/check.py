from dataclasses import dataclass


@dataclass
class CheckResult:
    url: str
    is_up: bool
    status_code: int | None  # None if the server never answered
    response_ms: float | None
    error: str | None


def check(url: str) -> CheckResult:
    """Request a URL once and report whether it is up. Must never raise."""
    raise NotImplementedError  # TODO: phase 1


if __name__ == "__main__":
    for url in (
        "https://ulaxir.github.io",
        "https://ulaxir.github.io/does-not-exist",
        "https://this-domain-does-not-exist.invalid",
    ):
        print(check(url))
