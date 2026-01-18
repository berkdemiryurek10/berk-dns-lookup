#!/bin/bash
# MongoDB Server User Data Script
apt-get update -y
apt-get install -y docker.io
systemctl start docker
systemctl enable docker
docker run -d -p 27017:27017 --name mongo --restart always mongo:latest
