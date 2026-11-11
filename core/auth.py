"""Autenticación con streamlit-authenticator — credenciales en Streamlit Secrets."""
import streamlit as st
import streamlit_authenticator as stauth


def _credentials() -> dict:
    """Convierte st.secrets["auth"]["users"] al formato que espera streamlit-authenticator."""
    users_raw = st.secrets.get("auth", {}).get("users", {})
    usernames = {}
    for username, data in users_raw.items():
        usernames[str(username)] = {
            "email": str(data.get("email", username)),
            "name": str(data.get("name", username)),
            "password": str(data["password"]),
        }
    return {"usernames": usernames}


def get_authenticator() -> stauth.Authenticate:
    if "_authenticator" not in st.session_state:
        cookie = st.secrets.get("auth", {}).get("cookie", {})
        st.session_state["_authenticator"] = stauth.Authenticate(
            _credentials(),
            str(cookie.get("name", "espanol_pro")),
            str(cookie.get("key", "CHANGE_THIS_KEY")),
            int(cookie.get("expiry_days", 30)),
        )
    return st.session_state["_authenticator"]


def is_authenticated() -> bool:
    return st.session_state.get("authentication_status") is True


def render_auth_page() -> None:
    _, col, _ = st.columns([1, 1.1, 1])
    with col:
        st.markdown("""
        <div style="text-align:center;margin:2.5rem 0 2rem;">
            <div style="font-size:3rem;">🇪🇸</div>
            <div style="font-size:1.7rem;font-weight:700;color:#c0392b;margin-top:0.3rem;">EspañolPro</div>
            <div style="color:#999;font-size:0.85rem;margin-top:0.25rem;">Nivel C1 · C2 · DELE Cervantes</div>
        </div>
        """, unsafe_allow_html=True)

    auth = get_authenticator()
    _, auth_status, _ = auth.login("Acceso privado", "main")

    if auth_status is False:
        _, col, _ = st.columns([1, 1.1, 1])
        with col:
            st.error("Correo o contraseña incorrectos.")
    elif auth_status is None:
        _, col, _ = st.columns([1, 1.1, 1])
        with col:
            st.caption("Escribe tu correo (como usuario) y contraseña.")
