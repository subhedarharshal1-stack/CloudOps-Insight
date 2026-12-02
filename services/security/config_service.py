from config.aws_config import get_aws_client


def get_config_recorders():
    config = get_aws_client("config")

    response = config.describe_configuration_recorders()
    recorders = response.get("ConfigurationRecorders", [])

    status_response = config.describe_configuration_recorder_status()
    statuses = status_response.get(
        "ConfigurationRecordersStatus", []
    )

    status_map = {
        item["name"]: item for item in statuses
    }

    results = []

    for recorder in recorders:
        name = recorder["name"]
        status = status_map.get(name, {})

        results.append({
            "Recorder Name": name,
            "Role ARN": recorder.get("roleARN", "N/A"),
            "Recording": status.get("recording", False),
            "Last Status": status.get("lastStatus", "Unknown"),
            "Last Start Time": str(
                status.get("lastStartTime", "N/A")
            ),
            "Last Stop Time": str(
                status.get("lastStopTime", "N/A")
            )
        })

    return results


def get_config_summary(recorders):
    return {
        "Total Recorders": len(recorders),
        "Recording Active": sum(
            1 for item in recorders if item["Recording"]
        ),
        "Recording Inactive": sum(
            1 for item in recorders if not item["Recording"]
        )
    }
