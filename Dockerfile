# Multi-stage build for drug discovery pipeline
FROM python:3.11-slim as builder

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    libboost-all-dev \
    libopenbabel-dev \
    cmake \
    git \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
WORKDIR /app
COPY pyproject.toml requirements.txt ./
RUN pip install --no-cache-dir --user -r requirements.txt

# Production stage
FROM python:3.11-slim as production

# Install runtime dependencies
RUN apt-get update && apt-get install -y \
    libboost-all-dev \
    libopenbabel-dev \
    && rm -rf /var/lib/apt/lists/*

# Create non-root user
RUN useradd --create-home --shell /bin/bash app

# Copy Python packages from builder
COPY --from=builder /root/.local /home/app/.local
ENV PATH=/home/app/.local/bin:$PATH

# Set working directory
WORKDIR /app

# Copy application code
COPY --chown=app:app drugdiscovery/ ./drugdiscovery/
COPY --chown=app:app service/ ./service/
COPY --chown=app:app configs/ ./configs/

# Create data directories
RUN mkdir -p data/cache results && chown -R app:app data results

# Switch to non-root user
USER app

# Set environment variables
ENV PYTHONPATH=/app
ENV PYTHONUNBUFFERED=1

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import drugdiscovery; print('OK')" || exit 1

# Default command
CMD ["python", "-m", "drugdiscovery", "--help"]

# Development stage
FROM production as development

USER root

# Install development dependencies
RUN pip install --no-cache-dir pytest pytest-cov black ruff mypy

USER app

# Install pre-commit hooks (optional)
# RUN pip install --no-cache-dir pre-commit

# Keep container running for development
CMD ["tail", "-f", "/dev/null"]
