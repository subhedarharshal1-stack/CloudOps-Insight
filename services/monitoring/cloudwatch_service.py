from config.aws_config import get_aws_client


def get_cloudwatch_alarms():
    cloudwatch = get_aws_client("cloudwatch")

    alarms = []
    paginator = cloudwatch.get_paginator("describe_alarms")

    for page in paginator.paginate():
        for alarm in page["MetricAlarms"]:
            alarms.append({
                "Alarm Name": alarm["AlarmName"],
                "Metric Name": alarm.get("MetricName", "N/A"),
                "Namespace": alarm.get("Namespace", "N/A"),
                "State": alarm["StateValue"],
                "State Reason": alarm.get("StateReason", "N/A"),
                "Threshold": alarm.get("Threshold", 0),
                "Comparison": alarm.get(
                    "ComparisonOperator", "N/A"
                ),
                "Evaluation Periods": alarm.get(
                    "EvaluationPeriods", 0
                )
            })

    return alarms


def get_cloudwatch_summary(alarms):
    return {
        "Total Alarms": len(alarms),
        "OK Alarms": sum(
            1 for alarm in alarms if alarm["State"] == "OK"
        ),
        "Alarm State": sum(
            1 for alarm in alarms if alarm["State"] == "ALARM"
        ),
        "Insufficient Data": sum(
            1 for alarm in alarms
            if alarm["State"] == "INSUFFICIENT_DATA"
        )
    }
