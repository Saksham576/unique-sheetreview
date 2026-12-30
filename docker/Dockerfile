# Installs this checkout, so each release image holds its own version.
FROM python:3.12-slim
WORKDIR /opt/sheetreview
COPY pyproject.toml README.md LICENSE ./
COPY unique_sheetreview unique_sheetreview
RUN pip install --no-cache-dir .
COPY docker/scan.py /opt/scan.py
WORKDIR /data
ENTRYPOINT ["python", "/opt/scan.py"]
CMD ["--help"]
