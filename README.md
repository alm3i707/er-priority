# ER Priority (HTTP version)

Educational simulation with fictional scenarios. Logic in `src/er_logic.py`, Cloudflare Python Worker in `src/worker.py`.

- `GET /` web page
- `POST /api/cases` body `{"codes":["A","D"]}` -> sorted cases
- `GET /api/cases?codes=A,D`
- `GET /cases.txt?codes=A,D` text download
- `GET /health`

Test: `python3 tests.py`
Deploy: `uv tool install workers-py && uvx pywrangler deploy` (or `npx wrangler deploy`)
Original CLI version kept in `cli_original.py`.
