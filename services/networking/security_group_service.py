from config.aws_config import get_aws_client


def get_security_groups():
    ec2 = get_aws_client("ec2")

    security_groups = []
    paginator = ec2.get_paginator("describe_security_groups")

    for page in paginator.paginate():
        for sg in page["SecurityGroups"]:
            name = next(
                (tag["Value"] for tag in sg.get("Tags", [])
                 if tag["Key"] == "Name"),
                sg.get("GroupName", "Unnamed")
            )

            inbound_rules = sg.get("IpPermissions", [])
            outbound_rules = sg.get("IpPermissionsEgress", [])

            security_groups.append({
                "Group ID": sg["GroupId"],
                "Group Name": name,
                "Description": sg.get("Description", ""),
                "VPC ID": sg.get("VpcId", "Unknown"),
                "Inbound Rules": len(inbound_rules),
                "Outbound Rules": len(outbound_rules),
                "Inbound Details": inbound_rules,
                "Outbound Details": outbound_rules
            })

    return security_groups


def get_security_group_summary(security_groups):
    return {
        "Total Security Groups": len(security_groups),
        "Groups With Inbound Rules": sum(
            1 for sg in security_groups if sg["Inbound Rules"] > 0
        ),
        "Groups With Outbound Rules": sum(
            1 for sg in security_groups if sg["Outbound Rules"] > 0
        )
    }
