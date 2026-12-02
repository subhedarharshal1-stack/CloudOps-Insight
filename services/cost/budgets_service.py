import boto3


def get_aws_budgets():
    # AWS Budgets API uses the us-east-1 endpoint
    budgets = boto3.client("budgets", region_name="us-east-1")
    sts = boto3.client("sts")

    account_id = sts.get_caller_identity()["Account"]

    response = budgets.describe_budgets(
        AccountId=account_id
    )

    budget_list = []

    for budget in response.get("Budgets", []):
        budget_list.append({
            "Budget Name": budget["BudgetName"],
            "Budget Type": budget["BudgetType"],
            "Time Unit": budget["TimeUnit"],
            "Limit Amount": float(
                budget["BudgetLimit"]["Amount"]
            ),
            "Currency": budget["BudgetLimit"]["Unit"],
            "Actual Spend": float(
                budget.get("CalculatedSpend", {})
                .get("ActualSpend", {})
                .get("Amount", 0)
            ),
            "Forecasted Spend": float(
                budget.get("CalculatedSpend", {})
                .get("ForecastedSpend", {})
                .get("Amount", 0)
            )
        })

    return budget_list


def get_budget_summary(budgets):
    return {
        "Total Budgets": len(budgets),
        "Total Budget Limit": round(
            sum(item["Limit Amount"] for item in budgets), 2
        ),
        "Total Actual Spend": round(
            sum(item["Actual Spend"] for item in budgets), 2
        ),
        "Total Forecasted Spend": round(
            sum(item["Forecasted Spend"] for item in budgets), 2
        )
    }
