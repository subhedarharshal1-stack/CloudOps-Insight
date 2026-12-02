from config.aws_config import get_aws_client


def get_vpcs():
    ec2 = get_aws_client("ec2")

    vpcs = []
    paginator = ec2.get_paginator("describe_vpcs")

    for page in paginator.paginate():
        for vpc in page["Vpcs"]:
            vpcs.append({
                "VPC ID": vpc["VpcId"],
                "Name": next(
                    (tag["Value"] for tag in vpc.get("Tags", [])
                     if tag["Key"] == "Name"),
                    "Unnamed"
                ),
                "CIDR Block": vpc["CidrBlock"],
                "State": vpc["State"],
                "Is Default": vpc["IsDefault"],
                "Tenancy": vpc["InstanceTenancy"]
            })

    return vpcs


def get_vpc_summary(vpcs):
    return {
        "Total VPCs": len(vpcs),
        "Default VPCs": sum(1 for vpc in vpcs if vpc["Is Default"]),
        "Custom VPCs": sum(1 for vpc in vpcs if not vpc["Is Default"])
    }
