import pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import accuracy_score, mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


print("SCIKIT-LEARN EXAMPLES")

data = pd.DataFrame(
    {
        "hours_studied": [1, 2, 3, 4, 5, 6, 7, 8],
        "attendance_rate": [0.60, 0.72, 0.75, 0.80, 0.86, 0.90, 0.93, 0.98],
        "exam_score": [52, 58, 63, 69, 76, 81, 88, 94],
    }
)

X = data[["hours_studied", "attendance_rate"]]
y_reg = data["exam_score"]
y_clf = (data["exam_score"] >= 75).astype(int)

X_train, X_test, y_train_reg, y_test_reg = train_test_split(
    X, y_reg, test_size=0.25, random_state=42
)

reg_model = LinearRegression()
reg_model.fit(X_train, y_train_reg)
reg_predictions = reg_model.predict(X_test)

print("\nRegression predictions:", reg_predictions.round(2))
print("Regression MSE:", round(mean_squared_error(y_test_reg, reg_predictions), 2))
print("Regression coefficients:", reg_model.coef_)
print("Regression intercept:", round(reg_model.intercept_, 2))

X_train, X_test, y_train_clf, y_test_clf = train_test_split(
    X, y_clf, test_size=0.25, random_state=42
)

clf_pipeline = Pipeline(
    [
        ("scaler", StandardScaler()),
        ("model", LogisticRegression()),
    ]
)

clf_pipeline.fit(X_train, y_train_clf)
clf_predictions = clf_pipeline.predict(X_test)

print("\nClassification predictions:", clf_predictions)
print("Classification accuracy:", round(accuracy_score(y_test_clf, clf_predictions), 2))
