#!/bin/bash
# Deployment Test Script
echo "Testing Health Check..."
curl -v http://localhost:5889/health
