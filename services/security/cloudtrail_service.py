from config.aws_config import get_aws_client


def get_cloudtrail_trails():
    cloudtrail = get_aws_client("cloudtrail")

    trails = []
    response = cloudtrail.describe_trails(
        includeShadowTrails=False
    )

    for trail in response.get("trailList", []):
        trail_name = trail["Name"]

        status = cloudtrail.get_trail_status(
            Name=trail_name
        )

        trails.append({
            "Trail Name": trail_name,
            "Trail ARN": trail.get("TrailARN", "N/A"),
            "Home Region": trail.get("HomeRegion", "N/A"),
            "Multi Region": trail.get("IsMultiRegionTrail", False),
            "Log File Validation": trail.get(
                "LogFileValidationEnabled", False
            ),
            "S3 Bucket": trail.get("S3BucketName", "N/A"),
            "Logging": status.get("IsLogging", False),
            "Latest Delivery Time": str(
                status.get("LatestDeliveryTime", "N/A")
            )
        })

    return trails


def get_cloudtrail_summary(trails):
    return {
        "Total Trails": len(trails),
        "Active Trails": sum(
            1 for trail in trails if trail["Logging"]
        ),
        "Inactive Trails": sum(
            1 for trail in trails if not trail["Logging"]
        ),
        "Multi Region Trails": sum(
            1 for trail in trails if trail["Multi Region"]
        )
    }
