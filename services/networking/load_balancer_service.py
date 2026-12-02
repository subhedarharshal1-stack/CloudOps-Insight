from config.aws_config import get_aws_client


def get_load_balancers():
    elbv2 = get_aws_client("elbv2")

    load_balancers = []
    paginator = elbv2.get_paginator("describe_load_balancers")

    for page in paginator.paginate():
        for lb in page["LoadBalancers"]:
            load_balancers.append({
                "Name": lb["LoadBalancerName"],
                "ARN": lb["LoadBalancerArn"],
                "Type": lb["Type"],
                "Scheme": lb["Scheme"],
                "State": lb["State"]["Code"],
                "VPC ID": lb.get("VpcId", "N/A"),
                "DNS Name": lb.get("DNSName", "N/A"),
                "Availability Zones": [
                    zone["ZoneName"]
                    for zone in lb.get("AvailabilityZones", [])
                ]
            })

    return load_balancers


def get_load_balancer_summary(load_balancers):
    return {
        "Total Load Balancers": len(load_balancers),
        "Application Load Balancers": sum(
            1 for lb in load_balancers if lb["Type"] == "application"
        ),
        "Network Load Balancers": sum(
            1 for lb in load_balancers if lb["Type"] == "network"
        ),
        "Gateway Load Balancers": sum(
            1 for lb in load_balancers if lb["Type"] == "gateway"
        )
    }
