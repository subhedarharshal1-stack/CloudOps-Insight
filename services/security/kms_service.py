from config.aws_config import get_aws_client


def get_kms_keys():
    kms = get_aws_client("kms")

    keys = []
    paginator = kms.get_paginator("list_keys")

    for page in paginator.paginate():
        for key in page["Keys"]:
            key_id = key["KeyId"]

            details = kms.describe_key(
                KeyId=key_id
            )["KeyMetadata"]

            keys.append({
                "Key ID": key_id,
                "Description": details.get("Description", "N/A"),
                "Key State": details["KeyState"],
                "Key Manager": details["KeyManager"],
                "Key Usage": details["KeyUsage"],
                "Enabled": details["Enabled"],
                "Creation Date": str(details["CreationDate"])
            })

    return keys


def get_kms_summary(keys):
    return {
        "Total Keys": len(keys),
        "Enabled Keys": sum(
            1 for key in keys if key["Enabled"]
        ),
        "Disabled Keys": sum(
            1 for key in keys if not key["Enabled"]
        ),
        "AWS Managed Keys": sum(
            1 for key in keys if key["Key Manager"] == "AWS"
        ),
        "Customer Managed Keys": sum(
            1 for key in keys if key["Key Manager"] == "CUSTOMER"
        )
    }
