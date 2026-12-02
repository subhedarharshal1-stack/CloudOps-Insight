from config.aws_config import get_aws_client


def get_internet_gateways():
    ec2 = get_aws_client("ec2")

    gateways = []
    paginator = ec2.get_paginator("describe_internet_gateways")

    for page in paginator.paginate():
        for igw in page["InternetGateways"]:

            name = next(
                (tag["Value"] for tag in igw.get("Tags", [])
                 if tag["Key"] == "Name"),
                "Unnamed"
            )

            attached_vpcs = [
                attachment.get("VpcId")
                for attachment in igw.get("Attachments", [])
            ]

            gateways.append({
                "Gateway ID": igw["InternetGatewayId"],
                "Name": name,
                "Attached VPCs": attached_vpcs,
                "State": (
                    igw["Attachments"][0]["State"]
                    if igw.get("Attachments")
                    else "Detached"
                )
            })

    return gateways


def get_internet_gateway_summary(gateways):
    return {
        "Total Internet Gateways": len(gateways),
        "Attached Gateways": sum(
            1 for gateway in gateways
            if gateway["Attached VPCs"]
        ),
        "Detached Gateways": sum(
            1 for gateway in gateways
            if not gateway["Attached VPCs"]
        )
    }
