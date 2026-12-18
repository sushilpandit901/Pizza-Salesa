import streamlit as st
import pandas as pd
import plotly.express as px
from style import title_style, kpi_style
from sidebar import sidebar


# Webpage Metadata
st.set_page_config(
    page_title='Pizza Sales Dashboard',
    page_icon='🍕',
    layout='wide'
)


# sidebar
filter_data = sidebar()
    
# Title
# markdown with css
st.markdown(title_style(title='Pizza Sales Dashboard'), 
            unsafe_allow_html=True)


# KPI(Key Performance Indicator)
total_revenue = filter_data['total_price'].sum()

# •	Total Pizzas Sold
total_pizza_sold = filter_data['quantity'].sum()

# •	Total Orders
total_orders = filter_data['order_id'].nunique()

# •	Average Order Value (AOV)
average_order_value = total_revenue / total_orders

# •	Average Pizza per Order
average_pizza_per_order = total_pizza_sold / total_orders

# show kpi
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    # st.metric('Total Revenue', f'${total_revenue:,.2f}')
    st.markdown(kpi_style('Total Revenue', f'${total_revenue:,.2f}'),
                unsafe_allow_html=True)
    
with col2:
    st.markdown(kpi_style('Total Pizza Sold', f'{total_pizza_sold:,}'),
                    unsafe_allow_html=True)

with col3:
    st.markdown(kpi_style('Total Orders', f'{total_orders:,}'),
                    unsafe_allow_html=True)
    
with col4:
    st.markdown(kpi_style('Average Order Value', f'${average_order_value:,.2f}'),
                    unsafe_allow_html=True)
    
with col5:
    st.markdown(kpi_style('Average Pizza / Order', f'${average_pizza_per_order:,.2f}'),
                    unsafe_allow_html=True)
        

# Tabs
overivew, time, top_bottom, raw_data = st.tabs([
    'Overview', 'Time Analysis', 'Top/Bottom Analysis', 'Raw Data'
])


with overivew:
    left, right = st.columns(2)
    
    with left:
        st.subheader('(%) of Sales by Category')
        # % of sales by category
        cat_pct = filter_data.groupby('pizza_category')['total_price'].sum().reset_index()

        fig = px.pie(
            cat_pct,
            names='pizza_category',
            values='total_price',
            hole=0.6
        )
        st.plotly_chart(fig, use_container_width=True)
        
        
    with right:
        st.subheader('Total Pizzas Sold by Pizza Category')
        # Total Pizzas Sold by Pizza Category
        category_sold = filter_data.groupby('pizza_category')['quantity'].sum().reset_index()
        
        fig = px.bar(
            category_sold,
            x = 'pizza_category',
            y='quantity'
        )
        st.plotly_chart(fig, use_container_width=True)
        
    # % Sales by Pizza Size & Category
    size_cat_sales = filter_data.groupby(['pizza_size', 'pizza_category'])['total_price'].sum().reset_index()
    
    st.subheader('% Sales by Pizza Size & Category')
    fig = px.bar(
        size_cat_sales,
        x='pizza_category',
        y='total_price',
        color='pizza_size',
        barmode='group',
        labels = {'pizza_size': 'Pizza Size', 'pizza_category': 'Pizza Category', 'total_price': 'Total Price'}
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
with time:
    left, right = st.columns(2)
    
    with left:
        daily_trend = filter_data.groupby('Order_Day')['total_price'].sum().reset_index()
        st.subheader('Sales by Day of Week')
        fig = px.bar(
            daily_trend,
            x='Order_Day',
            y='total_price',
            labels={'Order_Day': 'Weekdays', 'total_price': 'Total Revenue'}
        )
        
        st.plotly_chart(fig, width='content')
    
    with right:
        hourly_trend = filter_data.groupby('Order_Hour')['total_price'].sum().reset_index()
        st.subheader('Sales by Hour of Day')
        fig = px.line(
            hourly_trend,
            x='Order_Hour',
            y='total_price',
            markers='o'
        )
        fig.update_xaxes(
            dtick=1
        )
        
        st.plotly_chart(fig, width='content')
    
    # Monthly Trend 
    monthly_trend = filter_data.groupby('Order_Month').agg(
        Total_Revenue = ('total_price', 'sum'),
        Total_Orders = ('order_id', 'nunique')
    ).reset_index()
    
    fig = px.line(
        monthly_trend,
        x='Order_Month',
        y='Total_Revenue',
        markers='o',
    )
    
    fig.add_bar(
        x=monthly_trend['Order_Month'],
        y=monthly_trend['Total_Orders'],
        name='Orders',
        yaxis='y2',
        opacity=0.60
    )
    
    fig.update_layout(
        yaxis=dict(title='Total Revenue'),
        yaxis2=dict(title='Total Orders', overlaying='y', side='right'),
        hovermode = 'x unified'
    )
    
    st.plotly_chart(fig)
    
    with top_bottom:
        first, second = st.columns(2)
        with first:
            number = st.slider('Select Number of Pizzas', 5, 10)
        
        with second:
            data_dict = {'total_price': 'Total Revenue', 'total_orders': 'Total Orders'}
            data = st.radio(
                        'Select Data',
                        options=data_dict.keys(),
                        format_func = lambda x : data_dict.get(x)
                    )
            
            
        left, right = st.columns(2)
        with left:
            top_5 = filter_data.groupby('pizza_name').agg(
                    total_price = ('total_price', 'sum'),
                    total_orders = ('order_id', 'nunique')
                ).reset_index(
                ).sort_values(by=data, ascending=False).head(number)
            
            st.subheader('Top 5 Best Selling Pizza')
            
            fig = px.bar(
                top_5,
                x=data,
                y='pizza_name'
            )
            
            st.plotly_chart(fig)
        
        with right:
            bottom_5 = filter_data.groupby('pizza_name').agg(
                    total_price = ('total_price', 'sum'),
                    total_orders = ('order_id', 'nunique')
                ).reset_index(
                ).sort_values(by=data, ascending=True).head(number)
                
            st.subheader('Bottom 5 Least Selling Pizza')
                        
            fig = px.bar(
                bottom_5,
                x=data,
                y='pizza_name'
            )
            
            st.plotly_chart(fig)
        
        tree = filter_data.groupby(['pizza_category', 'pizza_size', 'pizza_name'])['total_price'].sum().reset_index()
        
        fig = px.treemap(
            tree,
            path=['pizza_category', 'pizza_size', 'pizza_name'],
            values='total_price'
        )
        
        st.plotly_chart(fig)
        
    # Search Data
    with raw_data:
        filter_data = filter_data.drop(columns=['Order_Day', 'Order_Month', 'month_num', 'Order_Hour'])
        
        with st.form('Filter Data'):
            input_data = st.text_input('Search', placeholder='Eg:.The Greek Pizza')
            submitted = st.form_submit_button('Search Pizza')
            
        if submitted:
            filter_data[
                filter_data['pizza_name'].str.contains(input_data, case=False, na=False)
            ]
        else:
            st.dataframe(filter_data)