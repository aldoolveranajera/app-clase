import numpy as np
import streamlit as st
import pandas as pd

st.write(''' # Predicción del peso  ''') #Titulo es predicción de peso
st.image("bascula.jpeg", caption="Predicción del peso de una persona.") #inserta la imagen, el otro texto es el pie de figura

st.header('Datos personales') #Encabezado
#se crea una función
def user_input_features():
  # Entrada de datos
  Edad = st.number_input('Edad:', min_value=0, max_value=100, value = 0, step = 1) #value es el valor que aparece por default
  Genero = st.number_input('Género (Mujer = 0, Hombre = 1):',  min_value=0, max_value=1, value = 0, step = 1)
  Altura = st.number_input('Estatura (en cm):', min_value=0, max_value=230, value = 0, step = 1)
  Cintura = st.number_input('Circunferencia de la cintura (en cm):', min_value=0, max_value=140, value = 0, step = 1)
  Brazo = st.number_input('Circunferencia del brazo (en cm):', min_value=0, max_value=50, value = 0, step = 1)
  IMC = st.number_input('Índice de masa corporal:', min_value=0, max_value=50, value = 0, step = 1)

#Agregamos nuestro conjunto de datos y sus nombres de columna deben ser iguales a las del archivo
  user_input_data = {'AGE': Edad,
                     'GENDER (1=M)': Genero,
                     'HEIGHT': Altura,
                     'WAIST': Cintura,
                     'ARM CIRC': Brazo,
                     'BMI': IMC,
                     }
#esta linea convierte el conjunto de datos en un dataframe
  features = pd.DataFrame(user_input_data, index=[0])

  return features

df = user_input_features()
datos =  pd.read_csv('BodyData_T.csv', encoding='latin-1')
X = datos.drop(columns='WEIGHT')
y = datos['WEIGHT']

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=1615252)
LR = LinearRegression()
LR.fit(X_train,y_train)

b1 = LR.coef_
b0 = LR.intercept_
prediccion = b0 + b1[0]*df['AGE'] + b1[1]*df['GENDER (1=M)'] + b1[2]*df['HEIGHT'] + b1[3]*df['WAIST'] + b1[4]*df['ARM CIRC'] + b1[5]*df['BMI']

st.subheader('Cálculo del peso')
st.write('El peso de la persona es ', prediccion)
