import pandas as pd
import streamlit as st
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from auth import require_login

require_login()
st.title("🤖 Классификация ирисов")


@st.cache_data
def load():
    ds = load_iris()
    return pd.DataFrame(ds.data, columns=ds.feature_names), pd.Series(ds.target), list(ds.target_names)


@st.cache_resource
def train(n_estimators, depth):
    X, y, _ = load()
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    model = make_pipeline(StandardScaler(),
                          RandomForestClassifier(n_estimators=n_estimators, max_depth=depth, random_state=42))
    model.fit(X_tr, y_tr)
    return model, accuracy_score(y_te, model.predict(X_te))


X, y, names = load()
n = st.slider("Число деревьев", 10, 300, 100, 10)
depth = st.slider("Максимальная глубина", 1, 10, 4)
model, acc = train(n, depth)
st.metric("Accuracy на тесте", f"{acc:.3f}")

st.subheader("Предсказание")
cols = st.columns(2)
values = {f: cols[i % 2].slider(f, float(X[f].min()), float(X[f].max()), float(X[f].mean()), key=f"m_{f}")
          for i, f in enumerate(X.columns)}
if st.button("Предсказать"):
    proba = model.predict_proba(pd.DataFrame([values]))[0]
    st.success(f"Класс: **{names[proba.argmax()]}**")
    st.bar_chart(pd.Series(proba, index=names, name="Вероятность"))
