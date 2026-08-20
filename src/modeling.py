"""Model training utilities for Customer Churn Analytics."""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from .preprocessing import (
    NUMERICAL_FEATURES,
    CATEGORICAL_FEATURES,
    build_preprocessor,
    prepare_target,
)


FEATURES = NUMERICAL_FEATURES + CATEGORICAL_FEATURES


def train_optimized_model(csv_path, random_state=42):
    """Train the optimized Gradient Boosting pipeline."""

    df = pd.read_csv(csv_path)

    X = df[FEATURES].copy()
    y = prepare_target(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=random_state,
        stratify=y,
    )

    model = GradientBoostingClassifier(
        learning_rate=0.1,
        max_depth=4,
        min_samples_leaf=2,
        min_samples_split=10,
        n_estimators=100,
        random_state=random_state,
    )

    pipeline = Pipeline(
        steps=[
            ("preprocessor", build_preprocessor()),
            ("model", model),
        ]
    )

    pipeline.fit(X_train, y_train)

    return pipeline, X_test, y_test


def save_model(pipeline, output_path):
    """Save a fitted model pipeline to disk."""

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    joblib.dump(pipeline, output_path)