from config.aws_config import get_aws_client


def get_lambda_functions():
    lam = get_aws_client("lambda")

    functions = []
    paginator = lam.get_paginator("list_functions")

    for page in paginator.paginate():
        for function in page["Functions"]:
            functions.append({
                "Function Name": function["FunctionName"],
                "Function ARN": function["FunctionArn"],
                "Runtime": function.get("Runtime", "Unknown"),
                "Memory (MB)": function["MemorySize"],
                "Timeout (Seconds)": function["Timeout"],
                "Code Size (Bytes)": function["CodeSize"],
                "Last Modified": function["LastModified"],
                "Architecture": function.get(
                    "Architectures", ["Unknown"]
                )[0]
            })

    return functions


def get_lambda_summary(functions):
    return {
        "Total Functions": len(functions),
        "Total Memory (MB)": sum(
            function["Memory (MB)"] for function in functions
        ),
        "Total Code Size (Bytes)": sum(
            function["Code Size (Bytes)"] for function in functions
        )
    }
