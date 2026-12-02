# CloudOps Insight  
### AWS Monitoring, Security & Cost Optimization Platform

**CloudOps Insight** is a Python-based cloud management platform designed to help users monitor and understand their AWS infrastructure through a centralized dashboard.

The platform collects information from multiple AWS services, presents resource details in an organized way, highlights selected security concerns, and helps identify possible opportunities to reduce cloud costs.

By bringing important AWS information into one place, CloudOps Insight makes cloud monitoring easier and more accessible.

---

## Project Overview

Managing multiple AWS services through separate console pages can make it difficult to understand the overall condition of a cloud environment.

CloudOps Insight addresses this challenge by connecting with AWS through **Boto3** and displaying infrastructure information through an interactive **Streamlit dashboard**.

Users can explore their cloud resources, review service configurations, monitor available metrics, and identify potential security and cost-related concerns.

The application is designed with a modular structure, allowing individual AWS service integrations to be maintained and expanded independently.

---

## Key Features

| Feature | Description |
|---|---|
| Centralized Dashboard | View AWS infrastructure information from one interface. |
| Compute Monitoring | Explore EC2 instances, Lambda functions, ECS, EKS and Auto Scaling groups. |
| Storage Monitoring | Monitor S3 buckets, EBS volumes and EFS file systems. |
| Network Monitoring | View VPCs, subnets, security groups, route tables, gateways and load balancers. |
| Database Monitoring | Retrieve information about RDS, DynamoDB and ElastiCache resources. |
| Security Monitoring | Review IAM information, KMS keys, CloudTrail and AWS Config details. |
| CloudWatch Monitoring | View CloudWatch alarms and available EC2 performance metrics. |
| Cost Management | Retrieve available AWS cost information and budget details. |
| Modular Architecture | Keep AWS service integrations separated into individual Python modules. |

---

## AWS Services Integrated

CloudOps Insight uses AWS APIs to retrieve information from the following services.

### 1. Compute
- Amazon EC2
- AWS Lambda
- Amazon ECS
- Amazon EKS
- AWS Auto Scaling

### 2. Storage
- Amazon S3
- Amazon EBS
- Amazon EFS

### 3. Networking
- Amazon VPC
- Subnets
- Security Groups
- Route Tables
- Internet Gateways
- NAT Gateways
- Network Interfaces
- Elastic Load Balancing

### 4. Database
- Amazon RDS
- Amazon DynamoDB
- Amazon ElastiCache

### 5. Security
- AWS IAM
- AWS Key Management Service (KMS)
- AWS CloudTrail
- AWS Config
- Amazon GuardDuty

*Some integrations, such as GuardDuty and Cost Explorer, depend on account eligibility, service activation and the required IAM permissions.*

### 6. Monitoring and Cost Management
- Amazon CloudWatch
- AWS Cost Explorer
- AWS Budgets

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Boto3 | Connects Python applications with AWS services |
| Streamlit | Builds the interactive dashboard |
| Pandas | Processes and organizes AWS resource data |
| Plotly | Creates interactive charts and visualizations |
| AWS CLI | Configures and verifies AWS access |
| Git & GitHub | Version control and project collaboration |
| Ubuntu WSL | Development environment |

---

## Project Architecture


```text
              User
               |
               v
       Streamlit Dashboard
               |
               v
        Application Core
               |
               v
          AWS Config
               |
               v
             Boto3
               |
       +-------+-------+
       |       |       |
     Compute Storage Network
       |       |       |
       +-------+-------+
               |
       +-------+-------+
       |       |       |
    Database Security Monitoring
       |       |       |
       +-------+-------+
               |
               v
         AWS Services

## Project Structure
│
├── app.py
├── app_backup.py
├── requirements.txt
├── README.md
│
├── config/
│   └── aws_config.py
│
├── core/
│   ├── dashboard_data.py
│   └── service_registry.py
│
├── dashboard/
│
├── services/
│   ├── compute/
│   ├── storage/
├── utils/

Each service category contains separate modules responsible for retrieving information from the corresponding AWS services.

---

## Installation and Setup

Follow these steps to run CloudOps Insight on your local system.

### Prerequisites

│
└── .gitignore
```
Make sure you have installed:

- Python 3.10 or later
- AWS CLI
│   ├── networking/
│   ├── database/
│
- Git
│
├── tests/
│   └── test_aws_connection.py
- An AWS account with appropriate IAM permissions

│   ├── security/
│   ├── monitoring/
│   └── cost/
### Step 1: Clone the Repository

```bash

```text
CloudOps-Insight/
git clone https://github.com/subhedarharshal1-stack/CloudOps-Insight.git
```

### Step 2: Open the Project Directory

```bash
cd CloudOps-Insight
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Ubuntu / WSL:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure AWS CLI

Configure your AWS credentials locally:

```bash
aws configure
```

Enter your IAM access key, secret access key, preferred AWS region and output format when prompted.

Verify your AWS connection:

```bash
aws sts get-caller-identity
```

### Step 6: Run the Application

```bash
streamlit run app.py
```

Open the local dashboard address displayed in your terminal, usually:

```text
http://localhost:8501
```

---

## Security Considerations

CloudOps Insight follows a security-conscious approach when connecting to AWS.

- AWS credentials are stored locally and are not hardcoded in the application.
- The `.gitignore` file excludes local AWS credentials, virtual environments and sensitive configuration files.
- IAM permissions should follow the principle of least privilege.
- Read-only permissions are preferred for monitoring operations.
- AWS credentials and secret access keys must never be uploaded to GitHub.
- The application should only be connected to AWS accounts that the user is authorized to access.

**Important:** The application retrieves information from AWS resources. Its monitoring integrations do not require creating additional infrastructure just to display existing resources.

---

## Project Team

**Developed by:**

- Harshal Subhedar
- Vaishnavi Dhanwat

**Project Area:** Cloud Computing, AWS and Python Development

---

## Project Objective

The main objective of CloudOps Insight is to simplify AWS infrastructure monitoring by providing a centralized view of cloud resources, security-related information and cost data.

The project also demonstrates how Python, Boto3 and Streamlit can be combined to build a practical cloud management application.

---

## Future Enhancements

The project can be extended with additional capabilities, including:

- Advanced security risk detection.
- More detailed cost analysis and optimization recommendations.
- Resource utilization trends and historical reports.
- Automated alerts for selected infrastructure conditions.
- Additional AWS service integrations.
- Exportable monitoring reports.
- Improved dashboard filtering and customization.

---

## Repository

**GitHub:**  
https://github.com/subhedarharshal1-stack/CloudOps-Insight

---

*CloudOps Insight – Making AWS infrastructure easier to monitor, understand and manage.*```

---
               |
               v
       Dashboard Display
               |
               v
       Processed AWS Data
4. AWS APIs return resource and monitoring information.
5. Python processes the collected information.
6. Streamlit presents the results through dashboard sections, tables and visualizations.

2. The application uses the configured AWS identity to establish a connection.
3. Boto3 communicates with the required AWS services.
**How it works:**

1. The user opens the CloudOps Insight dashboard.

