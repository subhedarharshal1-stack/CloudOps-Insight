import streamlit as st
import importlib


SERVICE_CONFIG = {
    "EC2": (
        "services.compute.ec2_service",
        "get_ec2_instances",
        "get_ec2_summary",
    ),
    "Lambda": (
        "services.compute.lambda_service",
        "get_lambda_functions",
        "get_lambda_summary",
    ),
    "ECS": (
        "services.compute.ecs_service",
        "get_ecs_clusters",
        "get_ecs_summary",
    ),
    "EKS": (
        "services.compute.eks_service",
        "get_eks_clusters",
        "get_eks_summary",
    ),
    "Auto Scaling": (
        "services.compute.autoscaling_service",
        "get_auto_scaling_groups",
        "get_autoscaling_summary",
    ),
    "S3": (
        "services.storage.s3_service",
        "get_s3_buckets",
        "get_s3_summary",
    ),
    "EBS": (
        "services.storage.ebs_service",
        "get_ebs_volumes",
        "get_ebs_summary",
    ),
    "EFS": (
        "services.storage.efs_service",
        "get_efs_file_systems",
        "get_efs_summary",
    ),
    "VPC": (
        "services.networking.vpc_service",
        "get_vpcs",
        "get_vpc_summary",
    ),
    "Subnets": (
        "services.networking.subnet_service",
        "get_subnets",
        "get_subnet_summary",
    ),
    "Security Groups": (
        "services.networking.security_group_service",
        "get_security_groups",
        "get_security_group_summary",
    ),
    "Route Tables": (
        "services.networking.route_table_service",
        "get_route_tables",
        "get_route_table_summary",
    ),
    "Internet Gateways": (
        "services.networking.internet_gateway_service",
        "get_internet_gateways",
        "get_internet_gateway_summary",
    ),
    "NAT Gateways": (
        "services.networking.nat_gateway_service",
        "get_nat_gateways",
        "get_nat_gateway_summary",
    ),
    "Network Interfaces": (
        "services.networking.network_interface_service",
        "get_network_interfaces",
        "get_network_interface_summary",
    ),
    "Load Balancers": (
        "services.networking.load_balancer_service",
        "get_load_balancers",
        "get_load_balancer_summary",
    ),
    "RDS": (
        "services.database.rds_service",
        "get_rds_instances",
        "get_rds_summary",
    ),
    "DynamoDB": (
        "services.database.dynamodb_service",
        "get_dynamodb_tables",
        "get_dynamodb_summary",
    ),
    "ElastiCache": (
        "services.database.elasticache_service",
        "get_elasticache_clusters",
        "get_elasticache_summary",
    ),
    "GuardDuty": (
        "services.security.guardduty_service",
        "get_guardduty_detectors",
        "get_guardduty_summary",
    ),
    "KMS": (
        "services.security.kms_service",
        "get_kms_keys",
        "get_kms_summary",
    ),
    "CloudTrail": (
        "services.security.cloudtrail_service",
        "get_cloudtrail_trails",
        "get_cloudtrail_summary",
    ),
    "AWS Config": (
        "services.security.config_service",
        "get_config_recorders",
        "get_config_summary",
    ),
    "CloudWatch Alarms": (
        "services.monitoring.cloudwatch_service",
        "get_cloudwatch_alarms",
        "get_cloudwatch_summary",
    ),
    "CloudWatch Metrics": (
        "services.monitoring.cloudwatch_metrics_service",
        "get_ec2_cpu_metrics",
        "get_ec2_cpu_summary",
    ),
    "Cost Explorer": (
        "services.cost.cost_explorer_service",
        "get_aws_costs",
        "get_cost_summary",
    ),
    "AWS Budgets": (
        "services.cost.budgets_service",
        "get_aws_budgets",
        "get_budget_summary",
    ),
}

@st.cache_data(ttl=300, show_spinner=False)
def load_service_data(service_name):
    """
    Load data and summary for one AWS service.
    Errors are isolated so other services can continue working.
    """

    if service_name == "IAM":
        try:
            module = importlib.import_module(
                "services.security.iam_service"
            )

            users = module.get_iam_users()
            roles = module.get_iam_roles()
            policies = module.get_iam_policies()

            return {
                "status": "success",
                "data": {
                    "Users": users,
                    "Roles": roles,
                    "Policies": policies,
                },
                "summary": module.get_iam_summary(),
                "error": None,
            }

        except Exception as error:
            return {
                "status": "error",
                "data": {},
                "summary": {},
                "error": str(error),
            }

    if service_name not in SERVICE_CONFIG:
        return {
            "status": "error",
            "data": [],
            "summary": {},
            "error": "Service configuration not found",
        }

    module_name, data_function, summary_function = (
        SERVICE_CONFIG[service_name]
    )

    try:
        module = importlib.import_module(module_name)

        data = getattr(module, data_function)()
        summary_func = getattr(module, summary_function)

        if service_name == "S3":
            summary = summary_func()
        else:
            summary = summary_func(data)

        return {
            "status": "success",
            "data": data,
            "summary": summary,
            "error": None,
        }

    except Exception as error:
        return {
            "status": "error",
            "data": [],
            "summary": {},
            "error": str(error),
        }


from concurrent.futures import ThreadPoolExecutor


def load_all_services():
    """Load all AWS services concurrently."""

    service_names = ["IAM"] + list(SERVICE_CONFIG.keys())

    results = {}

    with ThreadPoolExecutor(max_workers=8) as executor:
        futures = {
            service: executor.submit(load_service_data, service)
            for service in service_names
        }

        for service, future in futures.items():
            try:
                results[service] = future.result()
            except Exception as error:
                results[service] = {
                    "status": "error",
                    "data": [],
                    "summary": {},
                    "error": str(error)
                }

    return results
