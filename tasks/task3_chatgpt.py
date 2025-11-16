import pandas as pd
from sklearn.datasets import load_iris

def iris_mean_petal_width():
    iris = load_iris(as_frame=True)
    df = iris.frame

    result = (
        df.groupby("target")["petal width (cm)"]
        .mean()
        .reset_index()
        .rename(columns={
            "target": "species",
            "petal width (cm)": "mean_petal_width"
        })
    )

    # Map numeric target to species names
    result["species"] = result["species"].map(dict(enumerate(iris.target_names)))

    return result
