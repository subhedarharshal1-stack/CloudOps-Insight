import streamlit as st
import pandas as pd
import plotly.express as px

from core.dashboard_data import load_all_services
from core.service_registry import get_services_by_category
from config.aws_config import get_aws_account_info


# PAGE CONFIGURATION
st.set_page_config(
    page_title="CloudOps Insight",
    page_icon="☁️",
    layout="wide"
)


# CUSTOM HEADER
st.title("☁️ CloudOps Insight")
st.subheader("AWS Monitoring, Security & Cost Optimization Platform")

st.caption(
    "Centralized monitoring of AWS infrastructure, "
    "security, networking and costs."
)

st.divider()


# SIDEBAR
st.sidebar.title("☁️ CloudOps Insight")
st.sidebar.caption("AWS Management Dashboard")

categories = get_services_by_category()

page_options = ["Overview"] + list(categories.keys())

selected_page = st.sidebar.radio(
    "Navigation",
    page_options
)

st.sidebar.divider()

if st.sidebar.button("🔄 Refresh Dashboard"):
    st.cache_data.clear()
    st.rerun()


# AWS ACCOUNT INFORMATION
try:
    account_info = get_aws_account_info()

    st.sidebar.success("AWS Account Connected")
    st.sidebar.write(
        f"**Region:** {st.session_state.get('aws_region', 'ap-south-1')}"
    )

except Exception as error:
    account_info = {}
    st.sidebar.error(f"AWS Connection Error: {error}")


# LOAD AWS DATA
@st.cache_data(ttl=300, show_spinner=False)
def get_dashboard_data():
    return load_all_services()


with st.spinner("Collecting AWS resource information..."):
    results = get_dashboard_data()


# HELPER FUNCTIONS
def get_resource_count(result):
    data = result.get("data", [])

    if isinstance(data, list):
        return len(data)

    if isinstance(data, dict):
        return sum(
            len(value)
            for value in data.values()
            if isinstance(value, list)
        )

    return 0


def display_service(service_name):

    result = results.get(service_name, {})

    st.subheader(service_name)

    if not result:
        st.warning("Service data is unavailable.")
        return

    if result.get("status") != "success":
        st.error(
            f"Unable to retrieve {service_name} data."
        )

        with st.expander("View error details"):
            st.code(result.get("error", "Unknown error"))

        return

    summary = result.get("summary", {})
    data = result.get("data", {})

    # SUMMARY METRICS
    if summary:
        metric_columns = st.columns(
            min(len(summary), 4)
        )

        for index, (label, value) in enumerate(summary.items()):
            if isinstance(value, (list, tuple, set)):
               display_value = len(value)
            elif isinstance(value, dict):
               display_value = len(value)
            elif value is None:
               display_value = "N/A"
            else:
               display_value = value

            with metric_columns[index % len(metric_columns)]:
                st.metric(
                   label=label,
                   value=display_value
                )

    # DATA TABLE
    if isinstance(data, list):

        if data:
            st.markdown("#### Resource Details")
            st.dataframe(
                pd.DataFrame(data),
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("No resources found for this service.")

    elif isinstance(data, dict):

        for section, records in data.items():

            st.markdown(f"#### {section}")

            if records:
                st.dataframe(
                    pd.DataFrame(records),
                    use_container_width=True,
                    hide_index=True
                )
            else:
                st.info(f"No {section.lower()} found.")

    st.divider()


# OVERVIEW PAGE
if selected_page == "Overview":

    st.header("📊 AWS Infrastructure Overview")

    successful = sum(
        1 for item in results.values()
        if item.get("status") == "success"
    )

    failed = len(results) - successful

    total_resources = sum(
        get_resource_count(item)
        for item in results.values()
        if item.get("status") == "success"
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Integrated Services", len(results))
    col2.metric("Successful Services", successful)
    col3.metric("Services with Errors", failed)
    col4.metric("Total Resources", total_resources)

    st.divider()

    st.subheader("Service Health")

    health_data = []

    for service, result in results.items():
        health_data.append({
            "AWS Service": service,
            "Status": result.get("status", "unknown").upper(),
            "Resources": get_resource_count(result),
            "Error": result.get("error") or "-"
        })

    health_df = pd.DataFrame(health_data)

    st.dataframe(
        health_df,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Service Status Distribution")

    status_counts = health_df["Status"].value_counts().reset_index()
    status_counts.columns = ["Status", "Count"]

    fig = px.pie(
        status_counts,
        names="Status",
        values="Count",
        title="AWS Service Integration Status",
        hole=0.45
    )

    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "A successful service check means its API request succeeded. "
        "It does not necessarily mean the AWS resource is healthy."
    )


# CATEGORY PAGES
else:

    st.header(f"📁 {selected_page} Monitoring")

    selected_services = categories[selected_page]

    for service in selected_services:

        service_name = service.name

        if service_name == "CloudWatch":
            service_name = "CloudWatch Alarms"

        if service_name == "Cost Explorer":
            service_name = "Cost Explorer"

        display_service(service_name)


# FOOTER
st.divider()

st.caption(
    "CloudOps Insight | AWS Monitoring Platform | "
    "Developed by Harshal Subhedar and Vaishnavi Dhanwat"
)
