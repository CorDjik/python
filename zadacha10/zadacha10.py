import numpy as np
import pandas as pd
from sklearn import metrics, model_selection
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("winequality-red.csv")

X_train, X_test, y_train, y_test = model_selection.train_test_split(
    df.iloc[:, :-1], df.iloc[:, -1], test_size=0.2, random_state=0
)
rfc = RandomForestClassifier(random_state=0)
rfc.fit(X_train, y_train)

predicted = rfc.predict(X_test)
y_train_pred = rfc.predict(X_train)

print("Доля верных на обучающей:", np.mean(y_train_pred == y_train) * 100)
print("Доля верных на тестовой:", np.mean(predicted == y_test) * 100)
print("С точностью до одного балла:", np.mean(abs(predicted - y_test) <= 1) * 100)
print("Метрики:\n", metrics.classification_report(y_test, predicted, zero_division=0))
