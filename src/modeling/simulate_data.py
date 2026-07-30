"""
Simulate weekly MMM data with known ground-truth adstock/saturation
parameters, so model recovery can be checked against truth.
"""
import numpy as np
import pandas as pd

def simulate_mmm_data(n_weeks=104, seed=42):
    rng = np.random.default_rng(seed)
    # TODO: implement adstock + saturation ground truth generator
    dates = pd.date_range("2023-01-01", periods=n_weeks, freq="W")
    df = pd.DataFrame({"date": dates})
    return df

if __name__ == "__main__":
    df = simulate_mmm_data()
    df.to_parquet("data/processed/simulated_weekly.parquet")
