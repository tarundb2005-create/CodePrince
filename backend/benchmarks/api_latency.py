"""Run from backend with python -m benchmarks.api_latency in a fresh process.

Local baseline on Python 3.12 with FastAPI 0.141.1 and SQLAlchemy 2.1.10:
profile p50/p95 2.96/3.25 ms, question detail 3.18/3.85 ms.
These are sequential in-process measurements including SQLite and TestClient,
excluding network, external clients and concurrent load. Compare on the same
machine and dependency versions. No service-level guarantee is implied.
"""
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter_ns
from uuid import uuid4
import os

from fastapi.testclient import TestClient


def measure(client, path):
    samples = []
    for i in range(110):
        start = perf_counter_ns()
        response = client.get(path)
        elapsed = (perf_counter_ns() - start) / 1e6
        response.raise_for_status()
        if i >= 10:
            samples.append(elapsed)
    print(f'{path}: n=100 p50={median(samples):.2f} ms p95={sorted(samples)[94]:.2f} ms')


def main():
    with TemporaryDirectory() as tmp:
        os.environ['DATABASE_URL'] = 'sqlite:///' + (Path(tmp) / 'bench.db').as_posix()
        from app.main import app
        from app.db import engine
        try:
            with TestClient(app) as client:
                user = dict(email=f'bench-{uuid4().hex}@gmail.com', password='TestOnly!123',
                            registration_number='41142000001', full_name='Test Student',
                            academic_year='1st year', section='A', department='CSE')
                client.post('/api/auth/register', json=user).raise_for_status()
                slug = client.get('/api/questions').json()['items'][0]['slug']
                measure(client, '/api/profile/me')
                measure(client, '/api/questions/' + slug)
        finally:
            engine.dispose()


if __name__ == '__main__':
    main()
