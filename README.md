# chesscom-analysis

Clone project.

```bash
git clone [url]
cd chesscom-analysis/
```

Create env.

```bash
python3.14 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

Build and install pip package.

```bash
pip install build
python -m build
pip install dist/chesscom_analysis-1.0.0-py3-none-any.whl
```

Export config.

```bash
export CHESSCOM_USERNAME="your_username"
export API_TOKEN_LICHESS="your_token"
```
