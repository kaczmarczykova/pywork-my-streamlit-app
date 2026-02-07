import streamlit as st
import pandas as pd
import altair as alt

@st.cache_data #nemusim neustale dokola nacitat data
def load_data():
    df_data = pd.read_csv('CEN0101J.csv')

    df_data.rename(columns={
        'Druh PHM': 'PalivoDruh',
        'CENPHM1': 'PalivoId',
        'Měsíce': 'RokMesicText',
        'CasM': 'RokMesicId',
        'Hodnota': 'Cena'}
        , inplace=True)

    palivo_rename = {
        'Benzin automobilový bezolovnatý Natural 95 [Kč/l]': 'Natural 95 [Kč/l]',
        'Benzin automobilový bezolovnatý Super plus 98 [Kč/l]': 'Natural 98 [Kč/l]',
        'LPG [Kč/l]': 'LPG [Kč/l]',
        'Motorová nafta [Kč/l]': 'Nafta [Kč/l]',
        'Stlačený zemní plyn - CNG [Kč/kg]': 'CNG [Kč/kg]',
    }

    df_data['PalivoDruh'] = df_data['PalivoDruh'].replace(palivo_rename)

    df_data = df_data[['PalivoDruh', 'PalivoId', 'RokMesicText', 'RokMesicId', 'Cena']]

    df_data['Datum'] = pd.to_datetime(df_data['RokMesicId'])
    df_data['Rok'] = df_data['Datum'].dt.year
    df_data['Mesic'] = df_data['Datum'].dt.month

    return df_data

@st.cache_data
def load_categories(df_data):
    categories = df_data['PalivoDruh'].unique()
    return categories.tolist()

@st.cache_data
def load_group_data(df_data):
    return df_data.groupby(['Rok', 'PalivoDruh'])['Cena'].max().reset_index()

def load_data_by_category(df_group_data, category):
    return df_group_data[df_group_data['PalivoDruh'] == category]

def get_cost(df_selected_data, asc=True):
    return df_selected_data.sort_values('Cena', ascending=asc).iloc[0]

def load_data_by_category_max(df_group_data):
    return df_group_data['Cena'].max()

def load_data_by_category_min(df_group_data):
    return df_group_data['Cena'].min()


# initial load data
data = load_data()
group_data = load_group_data(data)


#layout
st.title("Přehled cen pohonných hmot")
st.header('Ceny pohonných hmot podle typu paliva')

    
selected_type = st.selectbox('Vyberte typ paliva', load_categories(data))
data_by_category = load_data_by_category(group_data, selected_type)

category_chart = alt.Chart(data_by_category).mark_line().encode(x='Rok:O', y='Cena:Q')
st.altair_chart(category_chart)

my_max_data = load_data_by_category_max(data_by_category)
my_min_data = load_data_by_category_min(data_by_category)

st.divider()


col_left, col_right = st.columns(2)
with col_left:
    st.metric(f'Nejnižší cena paliva ({selected_type})', f'{data_by_category['Cena'].min()} Kč')
with col_right:
    st.metric(f'Nejvyšší cena paliva ({selected_type})', f'{data_by_category['Cena'].max()} Kč')

#zjisti a vypis min a max cenu 
st.divider()

st.header('Ceny pohonných hmot podle typu paliva jiným kódem')

col_left, col_right = st.columns(2)
with col_left:
    st.metric("Nejnižší hodnota: ", my_min_data)
with col_right:
    st.metric("Nejvyšší hodnota: ", my_max_data)

