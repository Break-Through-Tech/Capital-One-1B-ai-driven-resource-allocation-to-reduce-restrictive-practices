# Dashboard

## Run the dashboard

From the repository root, create and activate a virtual environment, then
install the dashboard dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install streamlit pandas
python -m streamlit run notebooks/dashboard/app.py
```

On Windows PowerShell, activate the environment with
`.venv\Scripts\Activate.ps1` instead. Open the local URL Streamlit prints in
the terminal. Stop the dashboard with `Ctrl+C`.

## Update the dashboard

Dashboard pages are the Python files in the `sections/` folder. Edit an existing
page or create a new `.py` file here. To add a new page, register it in `app.py` with
`st.Page(...)` and include it in the `st.navigation(...)` page groups. Save
your changes and refresh the browser; restart Streamlit if needed.

## Add assets

Store dashboard images and other static assets in the `images/` folder. Build
paths relative to the Python file so they work regardless of where the
dashboard is launched:

```python
from pathlib import Path

ASSET_DIR = Path(__file__).parent / "images"
image_path = ASSET_DIR / "your-image.png"
```

Use the path with the appropriate Streamlit method, such as
`st.image(str(image_path))`. Keep asset filenames descriptive and use
web-friendly formats such as PNG, JPG, or SVG.
