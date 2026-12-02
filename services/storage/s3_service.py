import boto3
from config.aws_config import get_aws_client


def get_s3_buckets():

    s3 = get_aws_client("s3")

    response = s3.list_buckets()

    buckets = []

    for bucket in response.get("Buckets", []):

        bucket_name = bucket["Name"]

        try:
            location = s3.get_bucket_location(
                Bucket=bucket_name
            )

            region = location.get("LocationConstraint") or "us-east-1"

        except Exception:
            region = "Unknown"

        try:
            public_access = s3.get_public_access_block(
                Bucket=bucket_name
            )

            settings = public_access[
                "PublicAccessBlockConfiguration"
            ]

            public_block = all([
                settings.get("BlockPublicAcls", False),
                settings.get("IgnorePublicAcls", False),
                settings.get("BlockPublicPolicy", False),
                settings.get("RestrictPublicBuckets", False)
            ])

            security_status = (
                "All Public Access Blocked"
                if public_block
                else "Public Access Block Incomplete"
            )

        except s3.exceptions.NoSuchPublicAccessBlockConfiguration:
            security_status = "Public Access Block Not Configured"

        except Exception:
            security_status = "Unable to Check"

        buckets.append({

            "Bucket Name": bucket_name,

            "Creation Date": str(bucket["CreationDate"]),

            "Region": region,

            "Security Status": security_status

        })

    return buckets


def get_s3_summary():

    buckets = get_s3_buckets()

    return {
        "Total Buckets": len(buckets),
        "Buckets": buckets
    }
