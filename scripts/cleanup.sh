#!/bin/bash
# Cleanup Script
docker stop fcef9f0fbcb7 d183bb22a28e a65587e4a8a7 0cf46ab95736 986d16ff3edc d9bb875c5b52
docker rm fcef9f0fbcb7 d183bb22a28e a65587e4a8a7 0cf46ab95736 986d16ff3edc d9bb875c5b52
docker rmi 8791413fd25c d6b569590880 ca871a86d45a 865b95f46d98 c35e29c94501
