from config.aws_config import get_aws_client


def get_dynamodb_tables():
    dynamodb = get_aws_client("dynamodb")

    tables = []
    paginator = dynamodb.get_paginator("list_tables")

    for page in paginator.paginate():
        for table_name in page["TableNames"]:

            details = dynamodb.describe_table(
                TableName=table_name
            )["Table"]

            billing_mode = details.get(
                "BillingModeSummary", {}
            ).get("BillingMode", "PROVISIONED")

            tables.append({
                "Table Name": table_name,
                "Status": details["TableStatus"],
                "Item Count": details.get("ItemCount", 0),
                "Storage (Bytes)": details.get("TableSizeBytes", 0),
                "Billing Mode": billing_mode,
                "Creation Date": str(details.get("CreationDateTime", "N/A"))
            })

    return tables


def get_dynamodb_summary(tables):
    return {
        "Total Tables": len(tables),
        "Active Tables": sum(
            1 for table in tables if table["Status"] == "ACTIVE"
        ),
        "Total Items": sum(
            table["Item Count"] for table in tables
        ),
        "Total Storage (Bytes)": sum(
            table["Storage (Bytes)"] for table in tables
        )
    }
