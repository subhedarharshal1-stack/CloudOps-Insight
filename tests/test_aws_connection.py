from config.aws_config import get_aws_account_info


def main():
    try:
        account = get_aws_account_info()

        print("AWS connection successful!")
        print("Account ID:", account["Account"])
        print("Authenticated identity:", account["Arn"])

    except Exception as error:
        print("AWS connection failed.")
        print("Error:", error)


if __name__ == "__main__":
    main()
