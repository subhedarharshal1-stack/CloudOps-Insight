from dataclasses import dataclass


@dataclass(frozen=True)
class ServiceInfo:
    name: str
    category: str
    description: str


AWS_SERVICES = [

    # COMPUTE
    ServiceInfo("EC2", "Compute", "Virtual machine instances"),
    ServiceInfo("Lambda", "Compute", "Serverless functions"),
    ServiceInfo("ECS", "Compute", "Container services"),
    ServiceInfo("EKS", "Compute", "Kubernetes clusters"),
    ServiceInfo("Auto Scaling", "Compute", "Automatic instance scaling"),

    # STORAGE
    ServiceInfo("S3", "Storage", "Object storage buckets"),
    ServiceInfo("EBS", "Storage", "Block storage volumes"),
    ServiceInfo("EFS", "Storage", "Elastic file systems"),

    # NETWORKING
    ServiceInfo("VPC", "Networking", "Virtual private clouds"),
    ServiceInfo("Subnets", "Networking", "Network subnets"),
    ServiceInfo("Security Groups", "Networking", "Network access rules"),
    ServiceInfo("Route Tables", "Networking", "Network routing"),
    ServiceInfo("Internet Gateways", "Networking", "Internet connectivity"),
    ServiceInfo("NAT Gateways", "Networking", "Outbound network connectivity"),
    ServiceInfo("Network Interfaces", "Networking", "Elastic network interfaces"),
    ServiceInfo("Load Balancers", "Networking", "Traffic distribution"),

    # DATABASE
    ServiceInfo("RDS", "Database", "Relational database instances"),
    ServiceInfo("DynamoDB", "Database", "NoSQL database tables"),
    ServiceInfo("ElastiCache", "Database", "In-memory caching"),

    # SECURITY
    ServiceInfo("IAM", "Security", "Users, roles and policies"),
    ServiceInfo("GuardDuty", "Security", "Threat detection"),
    ServiceInfo("KMS", "Security", "Encryption key management"),
    ServiceInfo("CloudTrail", "Security", "AWS activity auditing"),
    ServiceInfo("AWS Config", "Security", "Resource configuration tracking"),

    # MONITORING
    ServiceInfo("CloudWatch Alarms", "Monitoring", "Alarm monitoring"),
    ServiceInfo("CloudWatch Metrics", "Monitoring", "Resource performance metrics"),

    # COST MANAGEMENT
    ServiceInfo("Cost Explorer", "Cost", "AWS spending analysis"),
    ServiceInfo("AWS Budgets", "Cost", "Budget monitoring"),
]


def get_services_by_category():
    grouped = {}

    for service in AWS_SERVICES:
        grouped.setdefault(service.category, []).append(service)

    return grouped
