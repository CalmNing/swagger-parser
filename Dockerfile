# Multi-stage Dockerfile for swagger-parser
FROM python:3.11-slim as base

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONHASHSEED=random \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    libffi-dev \
    && rm -rf /var/lib/apt/lists/*

# Create non-root user
RUN groupadd -r swagger && useradd -r -g swagger swagger

# Set work directory
WORKDIR /app

# Install Python dependencies
COPY requirements.txt pyproject.toml ./
RUN pip install --no-cache-dir -r requirements.txt

# Production stage
FROM base as production

# Copy source code
COPY swagger_parser/ ./swagger_parser/
COPY templates/ ./templates/
COPY *.py ./

# Install the package
RUN pip install -e .

# Change ownership
RUN chown -R swagger:swagger /app
USER swagger

# Expose port (if needed for future web interface)
# EXPOSE 8000

# Default command
ENTRYPOINT ["swagger-parser"]

# Development stage
FROM base as development

# Install development dependencies
RUN pip install --no-cache-dir -e .[dev,templates]

# Copy source code
COPY swagger_parser/ ./swagger_parser/
COPY templates/ ./templates/
COPY tests/ ./tests/
COPY *.py ./

# Install the package in development mode
RUN pip install -e .[dev,templates]

# Change ownership
RUN chown -R swagger:swagger /app
USER swagger

# Default command for development
CMD ["python", "-m", "pytest", "tests/", "-v"]
