#!/bin/bash
# Web Server User Data Script
apt-get update -y
apt-get install -y docker.io git
systemctl start docker
systemctl enable docker

# Projeyi Çek ve Başlat
cd /home/ubuntu
git clone https://github.com/ismetberk/dns-lookup-aws.git
cd dns-lookup-aws/application
docker build -t web-app .
docker run -d -p 5889:5889 --env MONGO_URI=mongodb://10.0.11.100:27017/ web-app
