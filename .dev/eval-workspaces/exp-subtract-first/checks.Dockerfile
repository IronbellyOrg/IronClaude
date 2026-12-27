# The image the old tests run in (part 06): no copy of this project, no network at run time.
# Build by hand: docker build -t exp-subtract-first-checks -f checks.Dockerfile .
FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends git && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir "pytest>=7.0.0" "click>=8.0.0" "rich>=13.0.0" "pyyaml>=6.0" "jsonschema>=4.0.0" "jinja2>=3.0" "pexpect>=4.9" "httpx>=0.27"
ENV HOME=/tmp PYTHONDONTWRITEBYTECODE=1
