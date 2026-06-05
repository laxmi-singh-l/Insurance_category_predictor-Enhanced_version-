# Insurance Premium Category Predictor

Simple frontend for predicting insurance premium categories.

## Prerequisites
- Python 3.8 or newer
- Internet access to install packages

## Quick setup (Windows)

1. Create and activate a virtual environment

PowerShell:
```
python -m venv venv
venv\Scripts\Activate.ps1
```

Command Prompt (cmd.exe):
```
python -m venv venv
venv\Scripts\activate.bat
```

2. Install dependencies

```
pip install streamlit requests
```

3. Run the frontend

By default the frontend expects an API at `http://127.0.0.1:8001/predict`.

```
streamlit run frontend.py
```

If your API is hosted at a different URL, set the `API_URL` environment variable before running Streamlit.

PowerShell example:
```
$env:API_URL = "http://your-api-host:8001/predict"
streamlit run frontend.py
```

CMD example:
```
set API_URL=http://your-api-host:8001/predict
streamlit run frontend.py
```

4. (Optional) Run the API

If the repository includes an API (for example in `app.py`), you can run it with a server such as Uvicorn. Example (if `app.py` defines a FastAPI `app` object):

```
pip install uvicorn fastapi
uvicorn app:app --reload --port 8001
```

## Notes
- The frontend is `frontend.py` and will POST JSON to the `API_URL` endpoint.
- Default `API_URL` used by the frontend: `http://127.0.0.1:8001/predict`.
- If you want, I can add a `requirements.txt` or a script to automate setup.


uv venv --python 3.12

## Docker issues found and fixed
1. `requirements.txt` encoding issue:
   - Problem: the file was saved as UTF-16 (BOM), which can break `pip install -r requirements.txt` in Linux Docker images.
   - Fix: rewrote `requirements.txt` in UTF-8 and kept only the API/runtime dependencies needed by this project.
2. Dependency set was too broad for this API image:
   - Problem: many unrelated pinned packages increased image build failures and dependency conflicts.
   - Fix: reduced requirements to the minimal runtime set (`fastapi`, `uvicorn`, `pandas`, `scikit-learn`).
3. Dockerfile install hardening:
   - Problem: pip was not explicitly upgraded before install.
   - Fix: Dockerfile now upgrades pip first, then installs dependencies with `--no-cache-dir`.

## Docker build and run
```bash
docker build -t insurance-category-predictor .
docker run --rm -p 8000:8000 insurance-category-predictor
```

If you still see a connection error like `dockerDesktopLinuxEngine` on Windows, start Docker Desktop first and wait until the engine is running.
