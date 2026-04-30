# Scikit-Learn Tutorial

Scikit-learn is the most common Python library for classical machine learning. It provides clean, consistent APIs for preprocessing, model training, evaluation, tuning, and pipelines.

If NumPy is about arrays and pandas is about tables, scikit-learn is about turning prepared data into predictive models.

## 1. Import Syntax

Different tasks use different modules, but common imports look like this:

```python
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
```

What this does:

- `model_selection` contains tools for splitting data and validation.
- `linear_model` contains models like linear regression and logistic regression.
- `metrics` contains evaluation functions.

Unlike NumPy and pandas, scikit-learn is usually imported by component instead of one short alias.

## 2. Core API Pattern

Most scikit-learn workflows follow this pattern:

```python
model = SomeModel()
model.fit(X_train, y_train)
predictions = model.predict(X_test)
```

What the syntax means:

- `SomeModel()` creates a model object.
- `fit(...)` trains the model using input features and target labels.
- `predict(...)` uses the trained model to make predictions.

This pattern is one of the most important things to learn in scikit-learn.

## 3. Features and Target

In scikit-learn:

- `X` usually means the feature matrix
- `y` usually means the target column

Example:

```python
X = df[["hours_studied", "attendance_rate"]]
y = df["exam_score"]
```

What this means:

- `X` contains the input variables the model uses to learn.
- `y` contains the value you want to predict.

## 4. Train/Test Split

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
```

What the arguments do:

- `test_size=0.2` keeps 20 percent of the data for testing.
- `random_state=42` makes the split reproducible.

Why this matters:

- Training data is used to learn patterns.
- Test data is used to evaluate how well the model generalizes.

## 5. A Simple Regression Example

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)
```

This model is used when the target is numeric, such as revenue, price, or score.

Useful learned attributes:

```python
model.coef_
model.intercept_
```

What they mean:

- `coef_` contains the learned weights for each feature.
- `intercept_` is the baseline prediction when features are zero.

## 6. A Simple Classification Example

```python
from sklearn.linear_model import LogisticRegression

classifier = LogisticRegression()
classifier.fit(X_train, y_train)
class_predictions = classifier.predict(X_test)
probabilities = classifier.predict_proba(X_test)
```

What this syntax does:

- `predict(...)` returns the predicted class.
- `predict_proba(...)` returns class probabilities.

Use classification when the target is a label like `"spam"` or `"not spam"`, or `1` vs `0`.

## 7. Model Evaluation

### Regression Metrics

```python
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

mean_squared_error(y_test, predictions)
mean_absolute_error(y_test, predictions)
r2_score(y_test, predictions)
```

What these mean:

- `mean_squared_error` penalizes larger mistakes more heavily.
- `mean_absolute_error` gives average absolute error.
- `r2_score` measures how much variance the model explains.

### Classification Metrics

```python
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

accuracy_score(y_test, class_predictions)
classification_report(y_test, class_predictions)
confusion_matrix(y_test, class_predictions)
```

These help you understand model quality beyond just guessing visually.

## 8. Preprocessing

Machine learning often works better when features are scaled or encoded.

### Standardization

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
```

Important difference:

- `fit_transform(...)` learns from training data and transforms it.
- `transform(...)` applies the same learned transformation to test data.

Do not fit the scaler separately on test data.

### Encoding Categories

```python
from sklearn.preprocessing import OneHotEncoder
```

This encoder converts categorical labels into numeric columns so models can use them.

## 9. Pipelines

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

pipeline = Pipeline(
    [
        ("scaler", StandardScaler()),
        ("model", LogisticRegression()),
    ]
)

pipeline.fit(X_train, y_train)
pipeline.predict(X_test)
```

Why pipelines matter:

- They combine preprocessing and modeling into one object.
- They reduce mistakes.
- They make cross-validation and deployment cleaner.

## 10. Cross-Validation

```python
from sklearn.model_selection import cross_val_score

scores = cross_val_score(model, X, y, cv=5)
scores.mean()
```

What this does:

- Splits the data into several folds.
- Trains and evaluates multiple times.
- Gives a more reliable estimate than one train/test split.

## 11. Hyperparameter Tuning

```python
from sklearn.model_selection import GridSearchCV
from sklearn.ensemble import RandomForestClassifier

grid = GridSearchCV(
    RandomForestClassifier(random_state=42),
    param_grid={"n_estimators": [50, 100], "max_depth": [None, 5, 10]},
    cv=3,
)

grid.fit(X_train, y_train)
grid.best_params_
grid.best_estimator_
```

What this syntax does:

- `param_grid` lists parameter combinations to try.
- `best_params_` gives the best parameter set found.
- `best_estimator_` gives the best trained model.

## 12. Common Models

Some common beginner-to-intermediate models:

- `LinearRegression`
- `LogisticRegression`
- `DecisionTreeClassifier`
- `RandomForestClassifier`
- `RandomForestRegressor`
- `KNeighborsClassifier`
- `KMeans`
- `SVC`

Each follows the same general `.fit()` and `.predict()` pattern.

## 13. Unsupervised Learning

Not all machine learning has labels.

### Clustering

```python
from sklearn.cluster import KMeans

kmeans = KMeans(n_clusters=3, random_state=42)
kmeans.fit(X)
clusters = kmeans.labels_
```

What this does:

- Groups similar observations together.
- `labels_` stores the cluster assignment for each row.

### Dimensionality Reduction

```python
from sklearn.decomposition import PCA

pca = PCA(n_components=2)
X_reduced = pca.fit_transform(X)
```

This reduces many features into fewer summary dimensions.

## 14. Advanced Topics

### ColumnTransformer

```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
```

This lets you apply different preprocessing to different column types, such as:

- scale numeric columns
- one-hot encode categorical columns

### Feature Importance

Some models expose:

```python
model.feature_importances_
```

This helps you see which features influenced the model most.

### Persistence

```python
import joblib

joblib.dump(model, "model.joblib")
loaded_model = joblib.load("model.joblib")
```

This saves trained models for reuse.

## 15. Common Scikit-Learn Functions and Methods to Know

- `train_test_split`
- `fit`
- `predict`
- `predict_proba`
- `fit_transform`
- `transform`
- `cross_val_score`
- `GridSearchCV`
- `Pipeline`
- `classification_report`
- `confusion_matrix`
- `mean_squared_error`

## 16. When Scikit-Learn Is Usually Used

Use scikit-learn when you need:

- regression models
- classification models
- clustering
- preprocessing pipelines
- model comparison
- hyperparameter tuning
- evaluation workflows

See [examples.py](./examples.py) for a runnable end-to-end example.
