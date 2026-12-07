# Notes

- **Broken:** `normalize_city()` matched `CITY_ALIASES` case-sensitively, `min_years()` returned `nums[-1]` (upper bound of ranges like `0-2 yrs`), and `dedupe()` compared `company`, `title`, and `city` case-sensitively.
- **Bug fixes:** Updated `normalize_city()` to `.strip().lower()` input before alias lookup, updated `min_years()` to return `min(int(n) for n in nums)`, and normalized `(company, title, city)` with `.strip().lower()` in `dedupe()`.
- **Search:** Added `search(jobs, city=None, role_contains=None, fresher_only=True)` in `jobfeed/feed.py` using `dedupe()`, `normalize_city()`, case-insensitive title substring matching, `is_fresher()`, and descending `posted_on` sorting on shallow dict copies.
- **API:** Created `main.py` and `requirements.txt` exposing FastAPI `GET /jobs` (`city`, `q`, `fresher_only=True`) by loading `data/jobs.json` and delegating directly to `search()`.
- **Kept / discarded:** Left `tests/test_feed.py`, `data/jobs.json`, and `fresher_feed()` untouched; kept `url` out of the `dedupe()` key; avoided duplicating filter logic in `main.py`.
