from config.aws_config import get_aws_client
from datetime import datetime, timedelta, timezone


def get_ec2_cpu_metrics():
    cloudwatch = get_aws_client("cloudwatch")

    end_time = datetime.now(timezone.utc)
    start_time = end_time - timedelta(hours=1)

    response = cloudwatch.get_metric_statistics(
        Namespace="AWS/EC2",
        MetricName="CPUUtilization",
        StartTime=start_time,
        EndTime=end_time,
        Period=300,
        Statistics=["Average", "Maximum"]
    )

    datapoints = response.get("Datapoints", [])

    datapoints.sort(key=lambda item: item["Timestamp"])

    return [
        {
            "Timestamp": str(point["Timestamp"]),
            "Average CPU (%)": round(point["Average"], 2),
            "Maximum CPU (%)": round(point["Maximum"], 2)
        }
        for point in datapoints
    ]


def get_ec2_cpu_summary(metrics):
    if not metrics:
        return {
            "Average CPU (%)": 0,
            "Maximum CPU (%)": 0,
            "Data Points": 0
        }

    return {
        "Average CPU (%)": round(
            sum(item["Average CPU (%)"] for item in metrics)
            / len(metrics), 2
        ),
        "Maximum CPU (%)": max(
            item["Maximum CPU (%)"] for item in metrics
        ),
        "Data Points": len(metrics)
    }
