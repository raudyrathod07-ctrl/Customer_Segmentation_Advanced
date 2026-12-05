
import pandas as pd
import numpy as np

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


def build_rfm(transactions):

    transactions["purchase_date"] = pd.to_datetime(
        transactions["purchase_date"]
    )

    snapshot_date = (
        transactions["purchase_date"].max()
        + pd.Timedelta(days=1)
    )

    rfm = transactions.groupby("customer_id").agg(

        recency=(
            "purchase_date",
            lambda x: (snapshot_date - x.max()).days
        ),

        frequency=("transaction_id", "count"),

        monetary=("amount", "sum")

    ).reset_index()

    return rfm


def run_kmeans(rfm, k=4):

    features = rfm[
        ["recency", "frequency", "monetary"]
    ].copy()

    features = np.log1p(features)

    scaler = StandardScaler()

    scaled_data = scaler.fit_transform(features)

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    result = rfm.copy()

    result["cluster"] = model.fit_predict(
        scaled_data
    )

    return result, model


def assign_segments(result):

    means = result.groupby("cluster")[
        ["recency", "frequency", "monetary"]
    ].mean()

    labels = {}

    for cluster, row in means.iterrows():

        if row["monetary"] > means["monetary"].median() and row["frequency"] > means["frequency"].median():

            labels[cluster] = "High Value Customers"

        elif row["recency"] > means["recency"].median():

            labels[cluster] = "At Risk Customers"

        elif row["frequency"] > means["frequency"].median():

            labels[cluster] = "Loyal Customers"

        else:

            labels[cluster] = "Regular Customers"

    result["segment"] = result["cluster"].map(labels)

    return result
