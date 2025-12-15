import streamlit as st
st.header(":red[Welcome to my salary prediction app]")

#importing libraries
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

#reading the data
df = pd.read_csv('Salary_dataset.csv')

with open('lin_reg.sav', 'rb') as m:
    model = pickle.load(m)
    

#df.drop('Unnamed: 0',axis= 1, inplace=True)
#st.dataframe(df)

Years_experience = st.number_input('enter years_experience here', min_value = 1, max_value = 10)
predicted_values = model.predict([[Years_experience]])


if st.button('Show predicted salary'):
    st.subheader(f"The predicted salary is ${np.round(predicted_values[0],2)}")
    