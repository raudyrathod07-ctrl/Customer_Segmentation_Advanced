
import streamlit as st
import pandas as pd
import plotly.express as px

from database import (
    load_customers,
    load_transactions,
    add_customer,
    add_transaction
)

from segmentation import (
    build_rfm,
    run_kmeans,
    assign_segments
)

st.set_page_config(
    page_title="Customer Segmentation",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Customer Segmentation System")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "Dashboard",
        "Customers",
        "Transactions",
        "Customer Segmentation"
    ]
)

try:
    customers = load_customers()
    transactions = load_transactions()
except Exception as e:
    st.error(f"Database connection error: {e}")
    st.stop()


# DASHBOARD

if page == "Dashboard":

    st.header("Business Dashboard")

    if transactions.empty:

        st.warning("No transaction records available.")

    else:

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Customers",
            transactions["customer_id"].nunique()
        )

        col2.metric(
            "Total Transactions",
            len(transactions)
        )

        col3.metric(
            "Total Revenue",
            f"₹{transactions['amount'].sum():,.2f}"
        )

        col4.metric(
            "Average Purchase",
            f"₹{transactions['amount'].mean():,.2f}"
        )

        monthly = transactions.copy()

        monthly["month"] = pd.to_datetime(
            monthly["purchase_date"]
        ).dt.to_period("M").astype(str)

        monthly = monthly.groupby(
            "month", as_index=False
        )["amount"].sum()

        fig = px.line(
            monthly,
            x="month",
            y="amount",
            markers=True,
            title="Monthly Sales Analysis"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# CUSTOMER MANAGEMENT

elif page == "Customers":

    st.header("Customer Management")

    with st.form("customer_form"):

        cid = st.text_input("Customer ID")

        name = st.text_input("Customer Name")

        email = st.text_input("Email Address")

        city = st.text_input("City")

        submit = st.form_submit_button(
            "Add Customer"
        )

        if submit:

            if cid and name:

                try:
                    add_customer(
                        cid, name, email, city
                    )

                    st.success("Customer added successfully!")

                    st.rerun()

                except Exception as e:
                    st.error(str(e))

            else:
                st.warning("Enter Customer ID and Name.")

    st.subheader("Customer Records")

    st.dataframe(
        customers,
        use_container_width=True
    )


# TRANSACTION MANAGEMENT

elif page == "Transactions":

    st.header("Purchase Transactions")

    with st.form("transaction_form"):

        customer_ids = customers[
            "customer_id"
        ].tolist()

        if customer_ids:

            cid = st.selectbox(
                "Select Customer",
                customer_ids
            )

        else:

            cid = None
            st.warning("Add customers first.")

        date = st.date_input("Purchase Date")

        amount = st.number_input(
            "Purchase Amount",
            min_value=0.01,
            value=500.0
        )

        submit = st.form_submit_button(
            "Add Transaction"
        )

        if submit and cid:

            try:

                add_transaction(
                    cid, date, amount
                )

                st.success(
                    "Transaction added successfully!"
                )

                st.rerun()

            except Exception as e:
                st.error(str(e))

    st.subheader("Transaction History")

    st.dataframe(
        transactions,
        use_container_width=True
    )


# CUSTOMER SEGMENTATION

elif page == "Customer Segmentation":

    st.header("Machine Learning Customer Segmentation")

    if transactions.empty:

        st.warning("No transactions available.")

    else:

        rfm = build_rfm(transactions)

        if len(rfm) < 2:

            st.warning(
                "At least two customers with transactions are required."
            )

        else:

            k = st.slider(
                "Select Number of Clusters",
                min_value=2,
                max_value=min(8, len(rfm)),
                value=min(4, len(rfm))
            )

            result, model = run_kmeans(
                rfm, k
            )

            result = assign_segments(result)

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Customers Segmented",
                len(result)
            )

            col2.metric(
                "Total Clusters",
                k
            )

            col3.metric(
                "Total Customer Spending",
                f"₹{result['monetary'].sum():,.2f}"
            )

            st.subheader("Customer Segmentation Chart")

            fig = px.scatter(
                result,
                x="frequency",
                y="monetary",
                color="segment",
                size="monetary",
                hover_name="customer_id",
                title="Customer Groups"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.subheader("Customer Segment Distribution")

            count = result["segment"].value_counts().reset_index()

            count.columns = [
                "Segment",
                "Customers"
            ]

            fig2 = px.pie(
                count,
                names="Segment",
                values="Customers",
                hole=0.4
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

            st.subheader("Customer RFM Report")

            st.dataframe(
                result,
                use_container_width=True
            )

            csv = result.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                "Download Customer Report",
                csv,
                "customer_segmentation.csv",
                "text/csv"
            )
