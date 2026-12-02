from config.aws_config import get_aws_client


def get_subnets():
    ec2 = get_aws_client("ec2")

    subnets = []
    paginator = ec2.get_paginator("describe_subnets")

    for page in paginator.paginate():
        for subnet in page["Subnets"]:
            name = next(
                (tag["Value"] for tag in subnet.get("Tags", [])
                 if tag["Key"] == "Name"),
                "Unnamed"
            )

            subnets.append({
                "Subnet ID": subnet["SubnetId"],
                "Name": name,
                "VPC ID": subnet["VpcId"],
                "CIDR Block": subnet["CidrBlock"],
                "Availability Zone": subnet["AvailabilityZone"],
                "Available IPs": subnet["AvailableIpAddressCount"],
                "State": subnet["State"],
                "Public IP Mapping": subnet["MapPublicIpOnLaunch"]
            })

    return subnets


def get_subnet_summary(subnets):
    return {
        "Total Subnets": len(subnets),
        "Public IP Mapping Enabled": sum(
            1 for subnet in subnets if subnet["Public IP Mapping"]
        ),
        "Public IP Mapping Disabled": sum(
            1 for subnet in subnets if not subnet["Public IP Mapping"]
        )
    }
