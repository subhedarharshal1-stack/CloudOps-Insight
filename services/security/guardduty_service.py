from config.aws_config import get_aws_client


def get_guardduty_detectors():
    guardduty = get_aws_client("guardduty")

    detectors = []
    detector_ids = guardduty.list_detectors()["DetectorIds"]

    for detector_id in detector_ids:
        details = guardduty.get_detector(
            DetectorId=detector_id
        )

        detectors.append({
            "Detector ID": detector_id,
            "Status": details["Status"],
            "Finding Publishing Frequency": details.get(
                "FindingPublishingFrequency", "Unknown"
            ),
            "Service Role": details.get(
                "ServiceRole", "N/A"
            ),
            "Created At": str(details.get("CreatedAt", "N/A"))
        })

    return detectors


def get_guardduty_summary(detectors):
    return {
        "Total Detectors": len(detectors),
        "Enabled Detectors": sum(
            1 for detector in detectors
            if detector["Status"] == "ENABLED"
        ),
        "Disabled Detectors": sum(
            1 for detector in detectors
            if detector["Status"] != "ENABLED"
        )
    }
