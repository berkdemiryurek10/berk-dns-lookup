#!/bin/bash
# VPC Creation: 10.0.0.0/16, 2 Public, 2 Private Subnets
aws ec2 create-vpc --cidr-block 10.0.0.0/16
