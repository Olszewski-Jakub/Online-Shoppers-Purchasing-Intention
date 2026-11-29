import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.metrics import f1_score, make_scorer, precision_score, recall_score
from sklearn.model_selection import StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


training_cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scoring = {
    "f1": make_scorer(f1_score, pos_label=True, zero_division=0),
    "precision": make_scorer(precision_score, pos_label=True, zero_division=0),
    "recall": make_scorer(recall_score, pos_label=True, zero_division=0),
    "accuracy": "accuracy",
}


def load_split(path):
    sessions = pd.read_csv(path, index_col="source_row", float_precision="round_trip")
    target = sessions.pop("Revenue")
    sessions["Weekend"] = sessions["Weekend"].astype(int)
    return sessions, target


def make_preprocessor():
    numeric = [
        "Administrative", "Administrative_Duration", "Informational",
        "Informational_Duration", "ProductRelated", "ProductRelated_Duration",
        "BounceRates", "ExitRates", "PageValues", "SpecialDay",
    ]
    categorical = [
        "Month", "VisitorType", "OperatingSystems", "Browser", "Region", "TrafficType",
    ]
    return ColumnTransformer([
        ("numeric", StandardScaler(), numeric),
        ("categorical", OneHotEncoder(handle_unknown="ignore"), categorical),
        ("weekend", "passthrough", ["Weekend"]),
    ])


def model_pipeline(estimator):
    return Pipeline([("preprocessing", make_preprocessor()), ("model", estimator)])
