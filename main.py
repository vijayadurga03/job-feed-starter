from pathlib import Path
from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(title="Fresher Job Feed")
DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"


def _clean_filter(value: str | None) -> str | None:
    """Treat omitted, blank, 'Any', or 'None' query values as no filter."""
    if value is None:
        return None
    cleaned = value.strip()
    if not cleaned or cleaned.lower() in {"any", "none"}:
        return None
    return cleaned


@app.get("/jobs")
def get_jobs(city: str | None = None, q: str | None = None, fresher_only: bool = True):
    jobs = load(DATA_PATH)
    return search(
        jobs,
        city=_clean_filter(city),
        role_contains=_clean_filter(q),
        fresher_only=fresher_only,
    )
