from config.aws_config import get_aws_client


def get_ecs_clusters():
    ecs = get_aws_client("ecs")

    cluster_arns = []
    paginator = ecs.get_paginator("list_clusters")

    for page in paginator.paginate():
        cluster_arns.extend(page["clusterArns"])

    if not cluster_arns:
        return []

    response = ecs.describe_clusters(
        clusters=cluster_arns,
        include=["STATISTICS"]
    )

    clusters = []

    for cluster in response["clusters"]:
        clusters.append({
            "Cluster Name": cluster["clusterName"],
            "Cluster ARN": cluster["clusterArn"],
            "Status": cluster["status"],
            "Running Tasks": cluster.get("runningTasksCount", 0),
            "Pending Tasks": cluster.get("pendingTasksCount", 0),
            "Active Services": cluster.get("activeServicesCount", 0),
            "Registered Instances": cluster.get(
                "registeredContainerInstancesCount", 0
            ),
            "Capacity Providers": cluster.get(
                "capacityProviders", []
            )
        })

    return clusters


def get_ecs_summary(clusters):
    return {
        "Total Clusters": len(clusters),
        "Active Clusters": sum(
            1 for cluster in clusters
            if cluster["Status"] == "ACTIVE"
        ),
        "Running Tasks": sum(
            cluster["Running Tasks"] for cluster in clusters
        ),
        "Active Services": sum(
            cluster["Active Services"] for cluster in clusters
        )
    }
