import streamlit as st
import pandas as pd
import numpy as np

## Titile of application
st.title("Hello stream lit")

## Display a simple text

st.write("This is a simple text")

##Create a simple Data Frame

df=pd.DataFrame({
    'first colm':[1,2,3,4],
    'second colm':[10,20,30,40]
})

## Display the dataframe
st.write("Here is the dataframe")
st.write(df)



## Create A Line chart
chart_data=pd.DataFrame(
    np.random.randn(20,3),columns=['a','b','c']
)
st.line_chart(chart_data)
