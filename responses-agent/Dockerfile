FROM python:3.12-slim

WORKDIR /app

# Install ca-certificates package
#RUN apt-get update && \
#    apt-get install -y ca-certificates && \
#    rm -rf /var/lib/apt/lists/*

# Copy your CA certificate
#COPY ca-certificate.pem /usr/local/share/ca-certificates/custom-ca.crt

# Update system CA store
#RUN update-ca-certificates

COPY . user_agent/
WORKDIR /app/user_agent

RUN if [ -f requirements.txt ]; then \
        pip install --no-input -r requirements.txt; \
    else \
        echo "No requirements.txt found"; \
    fi

#RUN python -c "import certifi; import shutil; shutil.copy('/etc/ssl/certs/ca-certificates.crt', certifi.where())" 2>/dev/null || true

# Set environment variables for various libraries
#ENV REQUESTS_CA_BUNDLE=/etc/ssl/certs/ca-certificates.crt \
#    SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt \
#    CURL_CA_BUNDLE=/etc/ssl/certs/ca-certificates.crt \
#    SSL_CERT_DIR=/etc/ssl/certs

EXPOSE 8088

CMD ["python", "app.py"]
