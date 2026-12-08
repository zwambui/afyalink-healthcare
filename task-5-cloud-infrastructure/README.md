# Task 5: Infrastructure as Code (IaC)

## 1. Overview

This task demonstrates Infrastructure as Code (IaC) by provisioning AWS cloud infrastructure using AWS CloudFormation.

The AfyaLink infrastructure was deployed in the AWS Singapore region (`ap-southeast-1`).

CloudFormation was selected as the IaC tool because it enables infrastructure resources to be defined, provisioned, and managed through a YAML template.

## 2. Infrastructure Architecture

The deployment provisions the following AWS resources:

- **Amazon VPC:** Isolated virtual network using CIDR `10.20.0.0/16`.
- **Public Subnet:** Subnet using CIDR `10.20.1.0/24`.
- **Internet Gateway:** Provides internet connectivity to the public subnet.
- **Route Table:** Routes external traffic through the Internet Gateway.
- **Route Table Association:** Associates the public subnet with the route table.
- **Security Group:** Controls inbound network traffic.
- **Amazon EC2:** Linux virtual machine using instance type `t3.micro`.

### Architecture Flow

Internet  
↓  
Internet Gateway  
↓  
Public Route Table  
↓  
Public Subnet  
↓  
Security Group  
↓  
AfyaLink EC2 Instance

## 3. CloudFormation Implementation

The infrastructure is defined in:

`infrastructure.yaml`

The template declares the required AWS resources, their configurations, and dependencies.

The deployment uses:
- AWS CloudFormation.
- YAML infrastructure template.
- Amazon Linux 2023 AMI retrieved from AWS Systems Manager Parameter Store.
- Existing EC2 key pair: `afyalink-task3-key`.
- AWS region: `ap-southeast-1`.

## 4. Resource Dependencies

CloudFormation manages dependencies between resources using intrinsic functions and explicit dependency declarations.

Examples:

- The public subnet references the VPC.
- The Internet Gateway attachment references the VPC and Internet Gateway.
- The internet route depends on the Internet Gateway attachment.
- The route table association references the public subnet and route table.
- The security group references the VPC.
- The EC2 instance references the subnet and security group.

These dependencies ensure resources are provisioned in the correct order.

## 5. Network Configuration

| Component | Configuration |
|---|---|
| AWS Region | ap-southeast-1 |
| VPC CIDR | 10.20.0.0/16 |
| Public Subnet CIDR | 10.20.1.0/24 |
| Public IP Assignment | Enabled |
| Internet Gateway | Configured |
| Default Route | 0.0.0.0/0 |
| Route Target | Internet Gateway |

The public subnet enables the EC2 instance to communicate with the internet through the Internet Gateway.

## 6. Security Group Rules

The AfyaLink security group controls inbound access to the EC2 instance.

| Protocol | Port | Source | Purpose |
|---|---:|---|---|
| TCP | 22 | Administrator public IP (/32) | SSH administration |
| TCP | 80 | 0.0.0.0/0 | HTTP access |
| TCP | 443 | 0.0.0.0/0 | HTTPS access |

SSH access is restricted to the administrator's public IP address rather than being exposed to the entire internet.

## 7. Deployment Commands

### Set deployment variables

```powershell
$Region = "ap-southeast-1"
$KeyName = "afyalink-task3-key"
$MyIP = (Invoke-RestMethod https://checkip.amazonaws.com).Trim() + "/32"
```

### Validate the CloudFormation template

```powershell
aws cloudformation validate-template `
    --template-body file://task-5-cloud-infrastructure/infrastructure.yaml `
    --region $Region
```

### Deploy the infrastructure

```powershell
aws cloudformation deploy `
    --template-file task-5-cloud-infrastructure/infrastructure.yaml `
    --stack-name afyalink-infrastructure `
    --parameter-overrides "KeyName=$KeyName" "MyIP=$MyIP" `
    --region $Region
```

## 8. Deployment Verification

The deployment was successfully completed using AWS CloudFormation.

The deployed stack can be inspected using:

```powershell
aws cloudformation describe-stacks `
    --stack-name afyalink-infrastructure `
    --region $Region `
    --query "Stacks[0].StackStatus" `
    --output text
```

To retrieve the provisioned resource outputs:

```powershell
aws cloudformation describe-stacks `
    --stack-name afyalink-infrastructure `
    --region $Region `
    --query "Stacks[0].Outputs" `
    --output table
```

The outputs include:
- VPC ID.
- Public subnet ID.
- Security group ID.
- EC2 instance ID.
- EC2 public IP address.

## 9. Conclusion

This task demonstrates automated AWS infrastructure provisioning through Infrastructure as Code.

AWS CloudFormation was used to define and deploy networking, security, and compute resources. Resource dependencies were configured to support an orderly deployment, while security group rules restrict administrative access.

The implementation provides a repeatable and manageable infrastructure foundation for the AfyaLink application.