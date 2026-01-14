#!/bin/bash
cd "$(dirname "$0")"

echo "============================================"
echo "  Trauma Training Analytics - Docker Launch"
echo "============================================"
echo ""
echo "Checking for Docker..."

if ! command -v docker &> /dev/null; then
    echo "ERROR: Docker is not installed or not running!"
    echo ""
    echo "Please install Docker Desktop from:"
    echo "https://www.docker.com/products/docker-desktop/"
    echo ""
    exit 1
fi

echo "Docker found! Starting application..."
echo ""
echo "This may take a few minutes on first run..."
echo ""

docker-compose up

echo ""
echo "Application stopped."
