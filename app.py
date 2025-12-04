import streamlit as st
import streamlit_authenticator as stauth

st.set_page_config(page_title="Générateur de hash BI+", layout="centered")

st.title("🔐 Générateur de hash pour BI+")

st.markdown(
    """
    Saisis un mot de passe ci-dessous, puis clique sur **Générer**.  
    Le hash Bcrypt s'affichera, tu pourras le copier dans les *Secrets* Streamlit.
    """
)

password = st.text_input("Mot de passe à hasher", type="password")

if st.button("Générer"):
    if not password:
        st.error("Merci de saisir un mot de passe.")
    else:
        hashed = stauth.Hasher().hash(password)
        st.success("Hash généré :")
        st.code(hashed)
        st.info("Copie ce hash et colle-le dans tes secrets (à la place de <HASH>).")
