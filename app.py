import streamlit as st
import pandas as pd
import altair as alt

st.title("Přehled ceny pohonných hmot")

@st.cache_data #nemusim neustale dokola nacitat data
def load_data():
    df_data = pd.read_csv('CEN0101J.csv')
     
    df_data = df_data[['Druh PHM', 'CENPHM1', 'Měsíce', 'CasM', 'Hodnota']]

    df_data.rename(columns={
    'Druh PHM': 'PalivoDruh',
    'CENPHM1': 'PalivoId',
    'Měsíce': 'RokMesicText',
    'CasM': 'RokMesicId',
    'Hodnota': 'Cena'}
    , inplace=True)

    df_data = df_data[['PalivoDruh', 'PalivoId', 'RokMesicText', 'RokMesicId', 'Cena']]

    df_data['Datum'] = pd.to_datetime(df_data['RokMesicId'])
    df_data['Rok'] = df_data['Datum'].dt.year
    df_data['Mesic'] = df_data['Datum'].dt.month

    df_data = df_data[['Rok','PalivoDruh', 'Cena']]

    return df_data

@st.cache_data
def load_data_by_category(category):
    df_data = pd.read_csv('CEN0101J.csv')
     
    df_data.rename(columns={
        'Druh PHM': 'PalivoDruh',
        'CENPHM1': 'PalivoId',
        'Měsíce': 'RokMesicText',
        'CasM': 'RokMesicId',
        'Hodnota': 'Cena'}
        , inplace=True)
    df_data = df_data[['PalivoDruh', 'PalivoId', 'RokMesicText', 'RokMesicId', 'Cena']]


def load_categories():
    df_data = pd.read_csv('CEN0101J.csv')     
    categories = df_data['Druh PHM'].unique()
    return categories.tolist()



my_data = load_data()
#st.dataframe(my_data, hide_index=True)
#my_data.info()


jmeno = st.text_input('Zadejte svoje jméno: ')

if jmeno:
    st.write(f'Ahoj, {jmeno}!')
else:
    st.write('Ještě jsi nezadal svoje jméno.')

st.selectbox('Vyberte prosím:', ['Benzín', 'LPG', 'Diesel'])

st.divider()

choice = st.selectbox('Vyberte prosím:',load_categories())
selected_data = load_data_by_category(choice)



st.divider()

tab_1, tab_2, tab_3 = st.tabs(['Graf', 'Data', 'Srovnání'])

with tab_1:

    st.altair_chart(
        alt.Chart(my_data)
        .mark_line()
        .encode(
            x='Rok:O',
            y='Cena:Q',
            color='PalivoDruh:N'
        ).interactive()
    )

with tab_2:
    st.dataframe(my_data, hide_index=True)

with tab_3:
    col_left, col_right = st.columns(2)

    with col_left:
        st.altair_chart(
        alt.Chart(my_data)
        .mark_line()
        .encode(
            x='Rok:O',
            y='Cena:Q',
            color=alt.Color('PalivoDruh:N', legend=alt.Legend(orient='bottom', columns=1))
        ).interactive(),
        use_container_width=True
    )
    
    with col_right:
        st.dataframe(my_data, hide_index=True)



