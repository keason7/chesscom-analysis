FROM python:3.14-slim

WORKDIR /app

# copy only necessary files
COPY pyproject.toml .
COPY README.md .
COPY LICENSE .
COPY requirements.txt .
COPY src ./src

# install build packages and build project
RUN pip install --upgrade pip setuptools wheel
RUN pip install .

# entrypoint command
ENTRYPOINT ["chesscom-analysis"]
