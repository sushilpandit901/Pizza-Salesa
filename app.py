import streamlit as st
import pandas as pd
import plotly.express as px
# Cache -> st.cache
def read_data (path:str) -> pd.DataFrame:
    df = pd.read_csv(path)
    return df

def clean_data(df:pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["order_date"] = pd.to_datetime(df["order_date"], format="mixed")
    df["order_time"] = pd.to_datetime(df["order_time"], format="mixed").dt.time
 
    # Feature engineering
    df["Order_Day"]    = df["order_date"].dt.day_name()
    df["Order_Month"]  = df["order_date"].dt.month_name()
    df["month_num"]    = df["order_date"].dt.month
    df["Order_Hour"]   = pd.to_datetime(df["order_time"], format="%H:%M:%S").dt.hour
 
    # Categorical ordering so plots sort correctly
    weekdays = ["Sunday", "Monday", "Tuesday", "Wednesday",
                "Thursday", "Friday", "Saturday"]
    df["Order_Day"] = pd.Categorical(df["Order_Day"], categories=weekdays, ordered=True)
 
    months = ["January", "February", "March", "April", "May", "June",
              "July", "August", "September", "October", "November", "December"]
    df["Order_Month"] = pd.Categorical(df["Order_Month"], categories=months, ordered=True)
 
    return df
    

df_raw = read_data('pizza_sales.csv')
df = clean_data(df_raw)

# Webpage Metadata
st.set_page_config(
    page_title=' '
)

# Sidebar
st.sidebar.header(
    'Filter Data'
)

# Fiter data using Pizza size
size=df['pizza_size'].unique()
filter_sizes = st.sidebar.multiselect(
    'pizza size',
    options=size,
    default=size
)    

# Fiter data using Pizza Categories
Categories=df['pizza_category'].unique()
filter_categories = st.sidebar.multiselect(
    'pizza  Categories',
    options=Categories,
    default= Categories   

)

filter_data = df[
    (df['pizza_category'].isin(filter_categories))&
    (df['pizza_size']).isin(filter_sizes)   
]



# % of sales by catagory
cat_pct = df.groupby('pizza_category')['total_price'].sum().reset_index()

fig = px.pie(
    cat_pct,
    names='pizza_category',
    values='total_price',
    hole=0.6
)
st.plotly_chart(fig)


