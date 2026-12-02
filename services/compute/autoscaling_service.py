from config.aws_config import get_aws_client


def get_auto_scaling_groups():
    autoscaling = get_aws_client("autoscaling")

    groups = []
    paginator = autoscaling.get_paginator(
        "describe_auto_scaling_groups"
    )

    for page in paginator.paginate():
        for group in page["AutoScalingGroups"]:
            groups.append({
                "Group Name": group["AutoScalingGroupName"],
                "Group ARN": group["AutoScalingGroupARN"],
                "Status": group.get("Status", "Active"),
                "Min Size": group["MinSize"],
                "Max Size": group["MaxSize"],
                "Desired Capacity": group["DesiredCapacity"],
                "Current Instances": len(group["Instances"]),
                "Availability Zones": group["AvailabilityZones"],
                "Health Check Type": group["HealthCheckType"],
                "Launch Template": group.get(
                    "LaunchTemplate", {}
                ).get("LaunchTemplateName", "N/A")
            })

    return groups


def get_autoscaling_summary(groups):
    return {
        "Total Auto Scaling Groups": len(groups),
        "Total Desired Capacity": sum(
            group["Desired Capacity"] for group in groups
        ),
        "Total Current Instances": sum(
            group["Current Instances"] for group in groups
        ),
        "Total Minimum Capacity": sum(
            group["Min Size"] for group in groups
        ),
        "Total Maximum Capacity": sum(
            group["Max Size"] for group in groups
        )
    }
