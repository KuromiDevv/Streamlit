"""Простая защита паролем. Пароль хранится в st.secrets["APP_PASSWORD"]."""
import hmac

import streamlit as st


def _expected_password():
    try:
        return st.secrets["APP_PASSWORD"]
    except Exception:  # секреты не заданы
        return None


def login_form():
    """Показывает форму входа. Возвращает True, если пользователь авторизован."""
    if st.session_state.get("auth_ok"):
        return True
    expected = _expected_password()
    if expected is None:
        st.error("Пароль не настроен: добавьте APP_PASSWORD в .streamlit/secrets.toml.")
        return False
    st.title("🔒 Вход")
    with st.form("login"):
        entered = st.text_input("Пароль", type="password")
        if st.form_submit_button("Войти"):
            # compare_digest защищает от атаки по времени ответа
            if hmac.compare_digest(entered.encode(), expected.encode()):
                st.session_state.auth_ok = True
                st.rerun()
            st.error("Неверный пароль.")
    return False


def require_login():
    """Вызывать первой командой на КАЖДОЙ странице: защита от обхода главной страницы."""
    if not st.session_state.get("auth_ok"):
        st.warning("Требуется вход. Откройте главную страницу и введите пароль.")
        st.stop()


def logout_button():
    if st.sidebar.button("Выйти"):
        st.session_state.auth_ok = False
        st.rerun()
