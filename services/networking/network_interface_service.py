from config.aws_config import get_aws_client


def get_network_interfaces():
    ec2 = get_aws_client("ec2")

    interfaces = []
    paginator = ec2.get_paginator("describe_network_interfaces")

    for page in paginator.paginate():
        for eni in page["NetworkInterfaces"]:

            interfaces.append({
                "Network Interface ID": eni["NetworkInterfaceId"],
                "Description": eni.get("Description", "N/A"),
                "VPC ID": eni.get("VpcId", "N/A"),
                "Subnet ID": eni.get("SubnetId", "N/A"),
                "Availability Zone": eni.get("AvailabilityZone", "N/A"),
                "Private IP": eni.get("PrivateIpAddress", "N/A"),
                "MAC Address": eni.get("MacAddress", "N/A"),
                "Status": eni.get("Status", "Unknown"),
                "Interface Type": eni.get("InterfaceType", "Unknown"),
                "Attached Instance": (
                    eni.get("Attachment", {}).get("InstanceId", "Not Attached")
                ),
                "Security Groups": [
                    sg["GroupId"] for sg in eni.get("Groups", [])
                ]
            })

    return interfaces


def get_network_interface_summary(interfaces):
    return {
        "Total Network Interfaces": len(interfaces),
        "In Use Interfaces": sum(
            1 for eni in interfaces if eni["Status"] == "in-use"
        ),
        "Available Interfaces": sum(
            1 for eni in interfaces if eni["Status"] == "available"
        )
    }
