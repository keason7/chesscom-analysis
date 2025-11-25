# Use official Python image
FROM python:3.14-slim

# Set working directory
WORKDIR /app

# Copy only the necessary files for building the package
COPY pyproject.toml .
COPY README.md .
COPY LICENSE .
COPY src ./src

# Install build tools
RUN pip install --upgrade pip setuptools wheel

# Build and install the package
RUN pip install .

# Set entrypoint to your CLI script
ENTRYPOINT ["chess-analysis"]
