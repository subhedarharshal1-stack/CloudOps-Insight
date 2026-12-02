from config.aws_config import get_aws_client


def get_iam_users():

    iam = get_aws_client("iam")

    users = []

    paginator = iam.get_paginator("list_users")

    for page in paginator.paginate():

        for user in page["Users"]:

            users.append({
                "Username": user["UserName"],
                "User ID": user["UserId"],
                "Created": str(user["CreateDate"]),
                "Password Last Used": str(
                    user.get("PasswordLastUsed", "Never")
                )
            })

    return users


def get_iam_roles():

    iam = get_aws_client("iam")

    roles = []

    paginator = iam.get_paginator("list_roles")

    for page in paginator.paginate():

        for role in page["Roles"]:

            roles.append({
                "Role Name": role["RoleName"],
                "Created": str(role["CreateDate"])
            })

    return roles


def get_iam_policies():

    iam = get_aws_client("iam")

    policies = []

    paginator = iam.get_paginator("list_policies")

    for page in paginator.paginate(Scope="All"):

        for policy in page["Policies"]:

            policies.append({
                "Policy Name": policy["PolicyName"],
                "Policy ID": policy["PolicyId"],
                "Attachment Count": policy["AttachmentCount"]
            })

    return policies


def get_iam_summary():

    users = get_iam_users()
    roles = get_iam_roles()
    policies = get_iam_policies()

    return {
        "Total Users": len(users),
        "Total Roles": len(roles),
        "Total Policies": len(policies)
    }
