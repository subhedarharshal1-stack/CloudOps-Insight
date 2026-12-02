from config.aws_config import get_aws_client


def get_nat_gateways():
    ec2 = get_aws_client("ec2")

    nat_gateways = []
    paginator = ec2.get_paginator("describe_nat_gateways")

    for page in paginator.paginate():
        for nat in page["NatGateways"]:

            nat_gateways.append({
                "NAT Gateway ID": nat["NatGatewayId"],
                "VPC ID": nat["VpcId"],
                "Subnet ID": nat["SubnetId"],
                "State": nat["State"],
                "Connectivity Type": nat.get(
                    "ConnectivityType", "Unknown"
                ),
                "Public IP": (
                    nat["NatGatewayAddresses"][0].get("PublicIp")
                    if nat.get("NatGatewayAddresses")
                    else "Not Available"
                ),
                "Private IP": (
                    nat["NatGatewayAddresses"][0].get("PrivateIp")
                    if nat.get("NatGatewayAddresses")
                    else "Not Available"
                )
            })

    return nat_gateways


def get_nat_gateway_summary(nat_gateways):
    return {
        "Total NAT Gateways": len(nat_gateways),
        "Available NAT Gateways": sum(
            1 for nat in nat_gateways if nat["State"] == "available"
        ),
        "Failed NAT Gateways": sum(
            1 for nat in nat_gateways if nat["State"] == "failed"
        ),
        "Pending NAT Gateways": sum(
            1 for nat in nat_gateways if nat["State"] == "pending"
        )
    }
