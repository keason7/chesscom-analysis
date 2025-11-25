# chesscom-analysis

## About

Analyse a Chess.com game within Lichess engine. In a single command line open directly a specific game or the latest chess.com game to a Lichess tab.

## Installation

### Pip package

<details>
<summary>Install</summary>
<br/>

Clone project.

```bash
git clone {project_url}
cd chesscom-analysis/
```

Create a virtual environment.

```bash
python -m venv .venv
source .venv/bin/activate
```

Install necessary requirements.

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Build the package.

```bash
pip install build
python -m build
pip install dist/{file_name}.whl
source .venv/bin/activate
```

</details>

<details>
<summary>Usage</summary>
<br/>

Export Lichess API token and chess.com username (optional: add it to `~/.bashrc`).

```bash
export API_TOKEN_LICHESS="token"
export CHESSCOM_USERNAME="username"
```

Launch from venv.

```bash
# analyze latest game
chesscom-analysis -l

# analyze a game by an ID
chesscom-analysis -i 1234

# show help
chesscom-analysis -h
```

Launch outside env.

```bash
deactivate

sudo ln -s /absolute/path/to/.venv/bin/chesscom-analysis /usr/local/bin/chesscom-analysis
```

</details>

### Source code

<details>
<summary>Install</summary>
<br/>

Clone project.

```bash
git clone {project_url}
cd chesscom-analysis/
```

Create a virtual environment.

```bash
python -m venv .venv
source .venv/bin/activate
```

Install necessary requirements.

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

</details>

<details>
<summary>Usage</summary>
<br/>

Create a .env file in project root or export Lichess API token and chess.com username (optional: add it to `~/.bashrc`).

```bash
# create dotenv file in project root
touch .env

# fill config within dotenv file
API_TOKEN_LICHESS="token"
CHESSCOM_USERNAME="username"

# OR

# export to terminal or ~/.bashrc
export API_TOKEN_LICHESS="token"
export CHESSCOM_USERNAME="username"
```

Launch from venv.

```bash
# analyze latest game
python src/run.py -l

# analyze a game by an ID
python src/run.py -i 1234

# show help
python src/run.py -h
```

</details>

### Docker

<details>
<summary>Install</summary>
<br/>

Print current images and containers.

```bash
# show containers
docker ps -a

# show images
docker images
```

Build the image.

```bash
docker build -t chesscom-analysis .
```

To remove the image.

```bash
docker rmi chesscom-analysis:latest
```

</details>

<details>
<summary>Usage</summary>
<br/>

Run the image. On linux an alias can be done for short command.

```bash
# show help
docker run --rm -e CHESSCOM_USERNAME=username -e API_TOKEN_LICHESS=token chesscom-analysis -h

# import latest game to Lichess and print Lichess game url
docker run --rm -e CHESSCOM_USERNAME=username -e API_TOKEN_LICHESS=token chesscom-analysis -l

# import a game by ID to Lichess and print Lichess game url
docker run --rm -e CHESSCOM_USERNAME=username -e API_TOKEN_LICHESS=token chesscom-analysis -i 1234


# to open the game to the browser add the following to the existing command

# linux
docker run --rm ... | xargs xdg-open > /dev/null 2>&1

# mac
docker run --rm -e ... | xargs open > /dev/null 2>&1

# windows
docker run --rm -e ... | ForEach-Object { Start-Process $* }
```

Full example.

```bash
docker run --rm -e CHESSCOM_USERNAME=username -e API_TOKEN_LICHESS=token chesscom-analysis -l | xargs xdg-open > /dev/null 2>&1
```

</details>
