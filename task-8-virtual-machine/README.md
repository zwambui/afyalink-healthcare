@'
# Task 8: Virtual Machine Setup and Configuration

## 1. Overview

A Linux-based virtual machine was provisioned using Amazon EC2.

## 2. VM Configuration

- Cloud provider: Amazon Web Services
- Region: ap-southeast-1
- Operating system: Ubuntu Linux
- Instance ID: i-054af6658f206abb8
- Instance type: t3.micro
- Virtualisation platform: AWS EC2
- Access method: SSH
- SSH port: 22

## 3. Resource Allocation

The t3.micro instance provides:
- 2 vCPUs
- 1 GiB RAM

## 4. Network and SSH Configuration

SSH access was configured through an EC2 security group.

- Protocol: TCP
- Port: 22
- Source: Restricted authorised public IP addresses

SSH connectivity was successfully verified using PowerShell Test-NetConnection.

## 5. Virtualisation Features

The virtual machine runs on AWS virtualised compute infrastructure.

EC2 provides virtualised CPU, memory, networking and storage resources, together with instance lifecycle management.

## 6. Verification

The following checks were performed:

- EC2 instance configuration inspected using AWS CLI.
- Linux virtual machine deployed and running.
- SSH security group rules inspected.
- TCP port 22 connectivity successfully tested.

## 7. Conclusion

The Linux virtual machine was successfully provisioned and configured with allocated compute resources and restricted SSH access using Amazon EC2.
'@ | Set-Content .\task-8-virtual-machine\README.md -Encoding utf8