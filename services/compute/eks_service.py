from config.aws_config import get_aws_client


def get_eks_clusters():
    eks = get_aws_client("eks")

    clusters = []
    paginator = eks.get_paginator("list_clusters")

    for page in paginator.paginate():
        for cluster_name in page["clusters"]:

            details = eks.describe_cluster(
                name=cluster_name
            )["cluster"]

            clusters.append({
                "Cluster Name": details["name"],
                "ARN": details["arn"],
                "Status": details["status"],
                "Kubernetes Version": details.get(
                    "version", "Unknown"
                ),
                "Platform Version": details.get(
                    "platformVersion", "Unknown"
                ),
                "Endpoint": details.get("endpoint", "N/A"),
                "Created At": str(details.get("createdAt", "N/A")),
                "VPC ID": details.get(
                    "resourcesVpcConfig", {}
                ).get("vpcId", "N/A"),
                "Endpoint Public Access": details.get(
                    "resourcesVpcConfig", {}
                ).get("endpointPublicAccess", False),
                "Endpoint Private Access": details.get(
                    "resourcesVpcConfig", {}
                ).get("endpointPrivateAccess", False)
            })

    return clusters


def get_eks_summary(clusters):
    return {
        "Total Clusters": len(clusters),
        "Active Clusters": sum(
            1 for cluster in clusters
            if cluster["Status"] == "ACTIVE"
        ),
        "Creating Clusters": sum(
            1 for cluster in clusters
            if cluster["Status"] == "CREATING"
        ),
        "Failed Clusters": sum(
            1 for cluster in clusters
            if cluster["Status"] == "FAILED"
        )
    }
