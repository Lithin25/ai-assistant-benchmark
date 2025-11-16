import pandas as pd
from sklearn.datasets import load_iris

def iris_mean_petal_width() -> pd.DataFrame:
    """
    Loads the Iris dataset, calculates the mean petal width for each species,
    and returns the result as a pandas DataFrame.

    :return: A DataFrame with columns ['species', 'mean_petal_width'].
    """
    iris = load_iris(as_frame=True)
    df = iris.frame

    species_map = {i: name for i, name in enumerate(iris.target_names)}
    df['species'] = iris.target.map(species_map)

    mean_df = (
        df.groupby('species')['petal width (cm)']
        .mean()
        .reset_index()
        .rename(columns={'petal width (cm)': 'mean_petal_width'})
    )

    return mean_df
