import streamlit as st
import polars as pl
from user import User

# Instanciando Classes
user = User()

# Initialize connection.
conn = st.connection("postgresql", type="sql")

# Perform query.
users = conn.query('SELECT * FROM login;', ttl="10m")
users  = pl.DataFrame(users)

with st.container(border=True):
    username = st.text_input("Usuário: ")
    pwd      = st.text_input("Senha: ", type='password')
    confirme = st.button("Confirmar") 

if confirme: 
    resultado = user.validate_login(users, username, pwd)
    if resultado == 'Login bem-sucedido':
        sheet = user.get_sheet(conn, users, user, username)
        st.subheader(f'{sheet["name"][0]} - life {sheet["current_hit_points"][0]}')
        
        a1, a2, a3 = st.columns([1,1,1])
        with a1:
            st.subheader(f'Força: {sheet["strength"][0]}')
        with a2:
            st.subheader(f'Destreza: {sheet["dexterity"][0]}')
        with a3:
            st.subheader(f'Constituição: {sheet["constitution"][0]}')
        
        b1, b2, b3 = st.columns([1,1,1])
        with b1:
            st.subheader(f'Carisma: {sheet["charisma"][0]}')
        with b2:
            st.subheader(f'Inteligência: {sheet["intelligence"][0]}')
        with b3:
            st.subheader(f'Sabedeoria: {sheet["wisdom"][0]}')