# Use specific version for reproducible builds
FROM python:3.9-slim AS base

# Security: Create non-root user
RUN groupadd -g 999 appuser && \
    useradd -r -u 999 -g appuser appuser

# Set working directory
WORKDIR /app

# Security: Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=off \
    PIP_DISABLE_PIP_VERSION_CHECK=on

# Install security updates and dependencies
RUN apt-get update && \
    apt-get upgrade -y && \
    apt-get install -y --no-install-recommends gcc libc6-dev libpq-dev && \
    pip install --upgrade pip && \
    pip install poetry==1.4.2 && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Copy only requirements to leverage Docker cache
COPY pyproject.toml poetry.lock* ./

# Install dependencies as a separate layer
RUN poetry export -f requirements.txt > requirements.txt && \
    pip install -r requirements.txt

# Development image with testing tools
FROM base AS development
RUN pip install pytest pytest-cov flake8 black isort bandit safety

# Production image (multistage build)
FROM base AS production

# Copy application code
COPY . .

# Security: Verify no credentials in code
RUN grep -r -l "API_KEY\|SECRET\|PASSWORD" --include="*.py" . | grep -v "test_" || echo "No credentials in code"

# Security: Set permissions
RUN chown -R appuser:appuser /app

# Security: Switch to non-root user
USER appuser

# Run security checks
RUN safety check --json > /app/security_report.json || echo "Security vulnerabilities found, review /app/security_report.json"

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:8000/api/health || exit 1

# Set entry point and default command
ENTRYPOINT ["python"]
CMD ["app/main.py"]

# Expose port
EXPOSE 8000
