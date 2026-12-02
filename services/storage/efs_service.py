from config.aws_config import get_aws_client


def get_efs_file_systems():

    """
    Retrieve EFS file systems from AWS.
    """

    efs = get_aws_client("efs")

    file_systems = []

    paginator = efs.get_paginator("describe_file_systems")

    for page in paginator.paginate():

        for fs in page["FileSystems"]:

            file_systems.append({

                "File System ID": fs["FileSystemId"],

                "Name": fs.get("Name", "Unnamed"),

                "Storage Size (Bytes)": fs.get(
                    "SizeInBytes", {}
                ).get("Value", 0),

                "Performance Mode": fs.get(
                    "PerformanceMode", "Unknown"
                ),

                "Throughput Mode": fs.get(
                    "ThroughputMode", "Unknown"
                ),

                "Encrypted": fs.get("Encrypted", False),

                "Lifecycle State": fs.get(
                    "LifeCycleState", "Unknown"
                ),

                "Creation Time": str(
                    fs.get("CreationTime", "Unknown")
                )

            })

    return file_systems


def get_efs_summary(file_systems):

    total = len(file_systems)

    encrypted = sum(
        1 for fs in file_systems
        if fs["Encrypted"]
    )

    available = sum(
        1 for fs in file_systems
        if fs["Lifecycle State"] == "available"
    )

    return {

        "Total File Systems": total,

        "Encrypted File Systems": encrypted,

        "Available File Systems": available

    }
