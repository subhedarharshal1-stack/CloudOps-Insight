from config.aws_config import get_aws_client
from datetime import date, timedelta


def get_aws_costs(days=30):
    ce = get_aws_client("ce")

    end_date = date.today()
    start_date = end_date - timedelta(days=days)

    response = ce.get_cost_and_usage(
        TimePeriod={
            "Start": start_date.isoformat(),
            "End": end_date.isoformat()
        },
        Granularity="DAILY",
        Metrics=["UnblendedCost"],
        GroupBy=[
            {
                "Type": "DIMENSION",
                "Key": "SERVICE"
            }
        ]
    )

    costs = []

    for result in response.get("ResultsByTime", []):
        for group in result.get("Groups", []):
            costs.append({
                "Date": result["TimePeriod"]["Start"],
                "Service": group["Keys"][0],
                "Cost": float(
                    group["Metrics"]["UnblendedCost"]["Amount"]
                ),
                "Currency": group["Metrics"]["UnblendedCost"]["Unit"]
            })

    return costs


def get_cost_summary(costs):
    total = sum(item["Cost"] for item in costs)

    service_costs = {}

    for item in costs:
        service = item["Service"]
        service_costs[service] = (
            service_costs.get(service, 0) + item["Cost"]
        )

    return {
        "Total Cost": round(total, 2),
        "Currency": costs[0]["Currency"] if costs else "N/A",
        "Services With Costs": len(service_costs),
        "Service Costs": {
            service: round(amount, 2)
            for service, amount in service_costs.items()
        }
    }
