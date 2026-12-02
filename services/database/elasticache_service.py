from config.aws_config import get_aws_client


def get_elasticache_clusters():
    elasticache = get_aws_client("elasticache")

    clusters = []
    paginator = elasticache.get_paginator(
        "describe_cache_clusters"
    )

    for page in paginator.paginate():
        for cluster in page["CacheClusters"]:
            clusters.append({
                "Cluster ID": cluster["CacheClusterId"],
                "Engine": cluster["Engine"],
                "Engine Version": cluster.get(
                    "EngineVersion", "Unknown"
                ),
                "Status": cluster["CacheClusterStatus"],
                "Node Type": cluster["CacheNodeType"],
                "Number of Nodes": cluster["NumCacheNodes"],
                "AZ": cluster.get(
                    "PreferredAvailabilityZone", "N/A"
                ),
                "Encryption At Rest": cluster.get(
                    "AtRestEncryptionEnabled", False
                ),
                "Encryption In Transit": cluster.get(
                    "TransitEncryptionEnabled", False
                )
            })

    return clusters


def get_elasticache_summary(clusters):
    return {
        "Total Clusters": len(clusters),
        "Available Clusters": sum(
            1 for cluster in clusters
            if cluster["Status"] == "available"
        ),
        "Encrypted At Rest": sum(
            1 for cluster in clusters
            if cluster["Encryption At Rest"]
        ),
        "Encrypted In Transit": sum(
            1 for cluster in clusters
            if cluster["Encryption In Transit"]
        )
    }
