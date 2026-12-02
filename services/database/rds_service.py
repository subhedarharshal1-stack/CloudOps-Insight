from config.aws_config import get_aws_client


def get_rds_instances():
    rds = get_aws_client("rds")

    databases = []
    paginator = rds.get_paginator("describe_db_instances")

    for page in paginator.paginate():
        for db in page["DBInstances"]:
            databases.append({
                "DB Instance ID": db["DBInstanceIdentifier"],
                "Engine": db["Engine"],
                "Engine Version": db["EngineVersion"],
                "Instance Class": db["DBInstanceClass"],
                "Status": db["DBInstanceStatus"],
                "Storage (GB)": db.get("AllocatedStorage", 0),
                "Multi AZ": db.get("MultiAZ", False),
                "Public Access": db.get("PubliclyAccessible", False),
                "Encrypted": db.get("StorageEncrypted", False),
                "Endpoint": db.get("Endpoint", {}).get("Address", "N/A"),
                "Availability Zone": db.get("AvailabilityZone", "N/A")
            })

    return databases


def get_rds_summary(databases):
    return {
        "Total Databases": len(databases),
        "Available Databases": sum(
            1 for db in databases if db["Status"] == "available"
        ),
        "Multi AZ Databases": sum(
            1 for db in databases if db["Multi AZ"]
        ),
        "Encrypted Databases": sum(
            1 for db in databases if db["Encrypted"]
        )
    }
