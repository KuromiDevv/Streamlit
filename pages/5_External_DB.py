import streamlit as st
from sqlalchemy import text

from auth import require_login

require_login()
st.title("🐘 Внешняя БД (PostgreSQL)")

try:
    conn = st.connection("postgresql", type="sql")
except Exception:
    st.info("Подключение не настроено. Добавьте секцию [connections.postgresql] в secrets "
            "(пример — в .streamlit/secrets.toml.example).")
    st.stop()

try:
    with conn.session as s:
        s.execute(text("CREATE TABLE IF NOT EXISTS ext_notes ("
                       "id SERIAL PRIMARY KEY, title TEXT NOT NULL, "
                       "created_at TIMESTAMP DEFAULT NOW())"))
        s.commit()
except Exception as exc:
    st.error(f"Не удалось подключиться к базе данных: {exc}")
    st.stop()

with st.form("ext_form", clear_on_submit=True):
    title = st.text_input("Заголовок")
    if st.form_submit_button("Добавить") and title.strip():
        with conn.session as s:
            s.execute(text("INSERT INTO ext_notes (title) VALUES (:t)"), {"t": title.strip()})
            s.commit()

rows = conn.query("SELECT id, title, created_at FROM ext_notes ORDER BY id DESC", ttl=0)
st.dataframe(rows, hide_index=True)
del_id = st.number_input("ID для удаления", min_value=0, step=1)
if st.button("Удалить") and del_id:
    with conn.session as s:
        s.execute(text("DELETE FROM ext_notes WHERE id = :i"), {"i": int(del_id)})
        s.commit()
    st.rerun()
