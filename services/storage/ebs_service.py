from config.aws_config import get_aws_client


def get_ebs_volumes():

    """
    Retrieve all EBS volumes from AWS.
    """

    ec2 = get_aws_client("ec2")

    volumes = []

    paginator = ec2.get_paginator("describe_volumes")

    for page in paginator.paginate():

        for volume in page["Volumes"]:

            attached_instances = []

            for attachment in volume.get("Attachments", []):

                attached_instances.append(
                    attachment["InstanceId"]
                )

            volumes.append({

                "Volume ID": volume["VolumeId"],

                "Volume Type": volume["VolumeType"],

                "Size (GB)": volume["Size"],

                "State": volume["State"],

                "Availability Zone": volume["AvailabilityZone"],

                "Encrypted": volume["Encrypted"],

                "Attached Instances": ", ".join(attached_instances) or "None",

                "Creation Time": str(volume["CreateTime"])

            })

    return volumes


def get_ebs_summary(volumes):

    total = len(volumes)

    attached = sum(
        1 for volume in volumes
        if volume["State"] == "in-use"
    )

    available = sum(
        1 for volume in volumes
        if volume["State"] == "available"
    )

    total_storage = sum(
        volume["Size (GB)"] for volume in volumes
    )

    return {

        "Total Volumes": total,

        "Attached Volumes": attached,

        "Available Volumes": available,

        "Total Storage (GB)": total_storage

    }
