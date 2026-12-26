"""Thin client around the Judge0 HTTP API."""
import base64
import re
import time

import httpx

from .. import config

transport: httpx.BaseTransport | None = None  # tests swap in a fake judge
BATCH_SIZE = 20  # Judge0's default MAX_SUBMISSION_BATCH_SIZE: larger batch requests get HTTP 400


def b64(text: str) -> str:
    return base64.b64encode(text.encode()).decode()


def unb64(value: str | None) -> str | None:
    return None if value is None else base64.b64decode(value).decode(errors="replace")


def memory_kb(problem, language_id: int) -> int:
    floor = next((lang.get("min_memory_kb", 0) for lang in config.LANGUAGES if lang["id"] == language_id), 0)
    return max(problem.memory_limit_kb, floor)


def same_output(actual: str | None, expected: str | None) -> bool:
    """Compare program output to the expected output, ignoring trailing whitespace."""
    def normalise(text):
        return "\n".join(line.rstrip(" \t\0\x0b") for line in re.split(r"\r\n|\r|\n", text or "")).rstrip(" \t\n\r\0\x0b")
    return normalise(actual) == normalise(expected)


def _chunks(items: list) -> list[list]:
    return [items[i:i + BATCH_SIZE] for i in range(0, len(items), BATCH_SIZE)]


def run_batch(problem, language_id: int, code: str, inputs: list[str], fields: str) -> list[dict]:
    """Submit one program per input and wait (up to 90 s) until Judge0 has finished all of them."""
    headers = {"X-Auth-Token": config.JUDGE0_AUTH_TOKEN} if config.JUDGE0_AUTH_TOKEN else {}
    batch = [{
        "source_code": b64(code),
        "language_id": language_id,
        "stdin": b64(stdin),
        "cpu_time_limit": problem.time_limit_ms / 1000,
        "memory_limit": memory_kb(problem, language_id),
    } for stdin in inputs]

    with httpx.Client(base_url=config.JUDGE0_URL, headers=headers, timeout=30, transport=transport) as http:
        tokens = []
        for chunk in _chunks(batch):
            response = http.post("/submissions/batch", params={"base64_encoded": "true"}, json={"submissions": chunk})
            response.raise_for_status()
            tokens += [item["token"] for item in response.json() if item.get("token")]
        if not tokens:
            raise RuntimeError("Judge0 accepted no submissions")

        groups = _chunks(tokens)
        finished: dict[int, list[dict]] = {}  # group number -> its results, once all are final
        deadline = time.monotonic() + 90
        while True:
            time.sleep(0.4)
            for number, group in enumerate(groups):
                if number in finished:
                    continue
                poll = http.get("/submissions/batch", timeout=15,
                                params={"tokens": ",".join(group), "base64_encoded": "true", "fields": fields})
                poll.raise_for_status()
                results = poll.json().get("submissions") or []
                if results and all((r or {}).get("status_id", 1) > 2 for r in results):
                    finished[number] = results
            if len(finished) == len(groups):
                return [r for number in range(len(groups)) for r in finished[number]]
            if time.monotonic() >= deadline:
                raise TimeoutError("Judge timed out")
