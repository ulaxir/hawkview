from dataclasses import dataclass
import time
import httpx

@dataclass#sirve para crear una clase que solo guarda datos
class CheckResult:
    url: str
    is_up: bool
    status_code: int | None  # None if the server never answered
    response_ms: float | None
    error: str | None


def check(url: str) -> CheckResult:
    """Request a URL once and report whether it is up. Must never raise."""
    try:
        inicio = time.perf_counter()
        response = httpx.get(url, timeout=10, follow_redirects=True)
        segundos = time.perf_counter() - inicio
    except httpx.RequestError as e:
        return CheckResult(
            url=url,
            is_up=False,
            status_code=None,
            response_ms=None,
            error=str(e),)
    return CheckResult(
            url=url,
            is_up=response.status_code >= 200 and response.status_code < 300,
            status_code=response.status_code,
            response_ms=segundos*1000,
            error=None,)

if __name__ == "__main__":
    for url in (
        "https://ulaxir.github.io",
        "https://ulaxir.github.io/does-not-exist",
        "https://this-domain-does-not-exist.invalid",
    ):
        print(check(url))
