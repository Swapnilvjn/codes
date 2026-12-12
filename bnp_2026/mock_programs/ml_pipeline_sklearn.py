"""Sklearn ML pipeline: synthetic data, preprocessing, grid search, save model."""
from sklearn.datasets import make_classification
from sklearn.model_selection import GridSearchCV, train_test_split, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
import joblib
import numpy as np


def train_and_save(path: str = 'model.pkl'):
    X, y = make_classification(n_samples=2000, n_features=20, n_informative=8, random_state=42)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    pipe = Pipeline([
        ('scaler', StandardScaler()),
        ('clf', LogisticRegression(max_iter=200))
    ])

    param_grid = {'clf__C': [0.01, 0.1, 1.0, 10.0]}
    gs = GridSearchCV(pipe, param_grid, cv=3, n_jobs=-1)
    gs.fit(X_train, y_train)

    best = gs.best_estimator_
    test_score = best.score(X_test, y_test)
    print('Best params:', gs.best_params_)
    print('Test accuracy:', test_score)

    joblib.dump(best, path)
    print('Model saved to', path)


if __name__ == '__main__':
    train_and_save()
