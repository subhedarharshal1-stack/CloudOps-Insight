import boto3
from config.aws_config import get_aws_client


def get_ec2_instances():
    """
    Retrieve all EC2 instances from AWS.
    """

    ec2 = get_aws_client("ec2")

    instances = []

    paginator = ec2.get_paginator("describe_instances")

    for page in paginator.paginate():

        for reservation in page["Reservations"]:

            for instance in reservation["Instances"]:

                instances.append({
                    "Instance ID": instance["InstanceId"],
                    "Instance Type": instance["InstanceType"],
                    "State": instance["State"]["Name"],
                    "Availability Zone": instance["Placement"]["AvailabilityZone"],
                    "Public IP": instance.get("PublicIpAddress", "N/A"),
                    "Private IP": instance.get("PrivateIpAddress", "N/A"),
                    "Launch Time": str(instance["LaunchTime"])
                })

    return instances


def get_ec2_summary(instances):

    total = len(instances)

    running = sum(
        1 for i in instances if i["State"] == "running"
    )

    stopped = sum(
        1 for i in instances if i["State"] == "stopped"
    )

    return {
        "Total Instances": total,
        "Running Instances": running,
        "Stopped Instances": stopped
    }
