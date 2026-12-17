import streamlit as st

from auth import login_form, logout_button

st.set_page_config(page_title="Мини-проект", page_icon="🚀", layout="wide")

if not login_form():
    st.stop()


def home():
    st.title("🚀 Мой мини-проект на Streamlit")
    st.write("«Персональный дашборд»: погода, заметки, анализ данных и модель машинного обучения. "
             "Выберите страницу в боковом меню слева.")
    st.markdown(
        """
- **Weather** — прогноз погоды из открытого API Open-Meteo
- **Notes** — заметки, сохранённые в базе данных SQLite
- **Model** — классификатор машинного обучения (из ЛР № 5)
- **Data** — анализ и визуализация данных Gapminder (из ЛР № 3–4)
- **External DB** — заметки во внешней PostgreSQL (по желанию)
"""
    )
    st.info("Данные SQLite на Streamlit Community Cloud могут сбрасываться при перезапуске "
            "приложения — для постоянного хранения нужна внешняя БД.")


# Навигация нового типа (повышенный уровень): группы страниц
pages = {
    "Главная": [st.Page(home, title="Главная", icon="🏠", default=True)],
    "Данные и API": [
        st.Page("pages/1_Weather.py", title="Weather", icon="⛅"),
        st.Page("pages/4_Data.py", title="Data", icon="📊"),
    ],
    "Хранилище": [
        st.Page("pages/2_Notes.py", title="Notes", icon="📝"),
        st.Page("pages/5_External_DB.py", title="External DB", icon="🐘"),
    ],
    "Машинное обучение": [st.Page("pages/3_Model.py", title="Model", icon="🤖")],
}
logout_button()
st.navigation(pages).run()
