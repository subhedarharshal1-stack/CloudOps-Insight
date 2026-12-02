import boto3
import streamlit as st


def get_aws_session():
    """
    Create an AWS session using the configured AWS credentials.
    Credentials are not stored in the source code.
    """
    region = st.session_state.get("aws_region", "ap-south-1")

    return boto3.Session(region_name=region)


def get_aws_client(service_name):
    """
    Create a Boto3 client for the requested AWS service.
    """
    session = get_aws_session()

    return session.client(service_name)


def get_aws_account_info():
    """
    Return the AWS account ID and authenticated identity.
    """
    session = get_aws_session()
    sts = session.client("sts")

    return sts.get_caller_identity()
