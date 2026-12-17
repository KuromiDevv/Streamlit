import plotly.express as px
import streamlit as st

from auth import require_login

require_login()
st.title("📊 Анализ данных Gapminder")


@st.cache_data
def load():
    return px.data.gapminder()


df = load()
year = st.select_slider("Год", options=sorted(df["year"].unique()), value=2007)
continents = st.multiselect("Континенты", sorted(df["continent"].unique()),
                            default=sorted(df["continent"].unique()))
data = df[(df["year"] == year) & df["continent"].isin(continents)]
if data.empty:
    st.warning("Выберите хотя бы один континент.")
    st.stop()

c1, c2 = st.columns(2)
c1.metric("Стран", data["country"].nunique())
c2.metric("Средняя продолжительность жизни", f"{data['lifeExp'].mean():.1f} лет")

fig = px.scatter(data, x="gdpPercap", y="lifeExp", size="pop", color="continent", hover_name="country",
                 log_x=True, size_max=55, template="plotly_white",
                 labels={"gdpPercap": "ВВП на душу населения, $", "lifeExp": "Продолжительность жизни, лет"},
                 title=f"ВВП и продолжительность жизни ({year})")
st.plotly_chart(fig)
st.caption(f"Лидер по продолжительности жизни в {year} г. — "
           f"{data.loc[data['lifeExp'].idxmax(), 'country']} ({data['lifeExp'].max():.1f} лет).")
