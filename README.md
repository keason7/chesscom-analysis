# chesscom-analysis

Clone project.

```bash
git clone [url]
cd chesscom-analysis/
```

Create env.

```bash
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

Deactivate venv

```bash
deactivate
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

```bash
# ls containers
docker ps -a
# ls images
docker images

# build image
docker build -t chesscom-analysis .

# rm image
docker rmi chesscom-analysis:latest

# linux
docker run --rm -e CHESSCOM_USERNAME=username -e API_TOKEN_LICHESS=token chesscom-analysis -l | xargs xdg-open > /dev/null 2>&1
# mac
docker run --rm -e CHESSCOM_USERNAME=username -e API_TOKEN_LICHESS=token chesscom-analysis -l | xargs open > /dev/null 2>&1
# win
docker run --rm -e CHESSCOM_USERNAME=username -e API_TOKEN_LICHESS=token chesscom-analysis -l | ForEach-Object { Start-Process $_ }
```
