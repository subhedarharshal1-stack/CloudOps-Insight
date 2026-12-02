from config.aws_config import get_aws_client


def get_route_tables():
    ec2 = get_aws_client("ec2")

    route_tables = []
    paginator = ec2.get_paginator("describe_route_tables")

    for page in paginator.paginate():
        for rt in page["RouteTables"]:

            name = next(
                (tag["Value"] for tag in rt.get("Tags", [])
                 if tag["Key"] == "Name"),
                "Unnamed"
            )

            routes = []

            for route in rt.get("Routes", []):
                routes.append({
                    "Destination": (
                        route.get("DestinationCidrBlock")
                        or route.get("DestinationIpv6CidrBlock")
                        or "Unknown"
                    ),
                    "Target": (
                        route.get("GatewayId")
                        or route.get("NatGatewayId")
                        or route.get("InstanceId")
                        or route.get("NetworkInterfaceId")
                        or "Local/Other"
                    ),
                    "State": route.get("State", "Unknown")
                })

            route_tables.append({
                "Route Table ID": rt["RouteTableId"],
                "Name": name,
                "VPC ID": rt["VpcId"],
                "Routes": routes,
                "Associated Subnets": [
                    association.get("SubnetId")
                    for association in rt.get("Associations", [])
                    if association.get("SubnetId")
                ],
                "Main Route Table": any(
                    association.get("Main", False)
                    for association in rt.get("Associations", [])
                )
            })

    return route_tables


def get_route_table_summary(route_tables):
    return {
        "Total Route Tables": len(route_tables),
        "Main Route Tables": sum(
            1 for rt in route_tables if rt["Main Route Table"]
        ),
        "Custom Route Tables": sum(
            1 for rt in route_tables if not rt["Main Route Table"]
        )
    }
