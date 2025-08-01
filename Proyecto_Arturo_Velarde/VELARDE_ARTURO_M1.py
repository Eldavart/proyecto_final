#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


# In[2]:


pd.set_option('display.max_columns', None)    # Mostrar todas las columnas
pd.set_option('display.width', None)          # Sin límite de ancho
pd.set_option('display.max_colwidth', 100)    # Ancho máximo por columna


# In[3]:


student_mat = pd.read_csv(r'/Users/cristinaperez/Documents/Proyecto_Arturo_Velarde/student/student-mat.csv', sep=';')
student_por = pd.read_csv(r'/Users/cristinaperez/Documents/Proyecto_Arturo_Velarde/student/student-por.csv', sep=';')


# In[4]:


porcentaje_nulos_mat = (student_mat.isnull().sum() / len(student_mat)) * 100
print(porcentaje_nulos_mat)


# In[5]:


porcentaje_nulos_por = (student_por.isnull().sum() / len(student_por)) * 100
print(porcentaje_nulos_por)


# In[6]:


student_mat.dtypes


# In[7]:


plt.figure(figsize=(8, 6))
sex_counts = student_mat['sex'].value_counts()
plt.bar(sex_counts.index, sex_counts.values, color=['lightblue', 'lightcoral'])
plt.title('Distribución de Alumnos por Sexo')
plt.xlabel('Sexo')
plt.ylabel('Número de Alumnos')


# In[8]:


student_por.head()


# In[9]:


columnas_categoricas = student_por.select_dtypes(include=['object']).columns.tolist()


# In[63]:


# Versión individual - un gráfico por variable
for columna in columnas_categoricas:
    plt.figure(figsize=(10, 6))

    valores = student_por[columna].value_counts()
    colors = plt.cm.Set3(np.linspace(0, 1, len(valores)))

    bars = plt.bar(valores.index, valores.values, color=colors)
    plt.title(f'Distribución de {columna}', fontsize=14, fontweight='bold')
    plt.xlabel(columna)
    plt.ylabel('Número de Estudiantes')
    plt.xticks(rotation=45, ha='right')

    # Agregar valores encima de las barras
    for bar, valor in zip(bars, valores.values):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, 
                str(valor), ha='center', va='bottom', fontweight='bold')

    # Agregar porcentajes
    total = len(student_por)
    for i, (categoria, valor) in enumerate(valores.items()):
        porcentaje = (valor/total)*100
        plt.text(i, valor/2, f'{porcentaje:.1f}%', 
                ha='center', va='center', fontweight='bold', color='white')

    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.show()

    print(f"\nResumen de {columna}:")
    print(f"- Valores únicos: {student_por[columna].nunique()}")
    print(f"- Valor más frecuente: {valores.index[0]} ({valores.iloc[0]} casos)")
    print("-" * 40)


# In[11]:


# Versión individual - un gráfico por variable
for columna in columnas_categoricas:
    plt.figure(figsize=(10, 6))

    valores = student_mat[columna].value_counts()
    colors = plt.cm.Set3(np.linspace(0, 1, len(valores)))

    bars = plt.bar(valores.index, valores.values, color=colors)
    plt.title(f'Distribución de {columna}', fontsize=14, fontweight='bold')
    plt.xlabel(columna)
    plt.ylabel('Número de Estudiantes')
    plt.xticks(rotation=45, ha='right')

    # Agregar valores encima de las barras
    for bar, valor in zip(bars, valores.values):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, 
                str(valor), ha='center', va='bottom', fontweight='bold')

    # Agregar porcentajes
    total = len(student_mat)
    for i, (categoria, valor) in enumerate(valores.items()):
        porcentaje = (valor/total)*100
        plt.text(i, valor/2, f'{porcentaje:.1f}%', 
                ha='center', va='center', fontweight='bold', color='white')

    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.show()

    print(f"\nResumen de {columna}:")
    print(f"- Valores únicos: {student_mat[columna].nunique()}")
    print(f"- Valor más frecuente: {valores.index[0]} ({valores.iloc[0]} casos)")
    print("-" * 40)


# In[12]:


df_dummies_por = pd.get_dummies(student_por, 
                           columns=columnas_categoricas,  # Especificar qué columnas convertir
                           drop_first=True,               # Eliminar la primera categoría para evitar multicolinealidad
                           prefix_sep='_') 


# In[13]:


df_dummies_mat = pd.get_dummies(student_mat, 
                           columns=columnas_categoricas,  # Especificar qué columnas convertir
                           drop_first=True,               # Eliminar la primera categoría para evitar multicolinealidad
                           prefix_sep='_') 


# In[14]:


df_dummies_mat_ind = df_dummies_mat.drop('G3', axis=1)
df_dummies_por_ind = df_dummies_por.drop('G3', axis=1)


# In[37]:


df_dummies_mat_ind.shape


# In[ ]:





# In[16]:


variables_int64_por = df_dummies_por.select_dtypes(include=['int64']).columns.tolist()
variables_int64_mat = df_dummies_mat.select_dtypes(include=['int64']).columns.tolist()


# In[17]:


variables_int64_por


# In[18]:


variable_dependiente_mat = df_dummies_mat['G3']
variable_dependiente_por = df_dummies_por['G3']


# In[64]:


import matplotlib.pyplot as plt
import numpy as np

# Gráfico simple para variable continua
plt.figure(figsize=(10, 6))
plt.hist(y_mat, bins=20, alpha=0.7, color='skyblue', edgecolor='black')
plt.title(f'Distribución de {variable_dependiente_mat}', fontsize=14, fontweight='bold')
plt.xlabel(variable_dependiente_mat)
plt.ylabel('Frecuencia')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()



# In[65]:


import matplotlib.pyplot as plt
import numpy as np

# Gráfico simple para variable continua
plt.figure(figsize=(10, 6))
plt.hist(y_mat, bins=20, alpha=0.7, color='skyblue', edgecolor='black')
plt.title(f'Distribución de {variable_dependiente_por}', fontsize=14, fontweight='bold')
plt.xlabel(variable_dependiente_por)
plt.ylabel('Frecuencia')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()



# In[38]:


variable_dependiente_mat.shape


# In[19]:


df_por_ind_por = df_dummies_por[variables_int64_por]
df_por_ind_mat = df_dummies_por[variables_int64_mat]


# In[20]:


df_por_ind_por = df_por_ind_por.drop('G3', axis=1)
df_por_ind_mat = df_por_ind_mat.drop('G3', axis=1)


# In[21]:


correlaciones_objetivo_por = df_por_ind_por.corrwith(variable_dependiente_por)
correlaciones_objetivo_por


# In[ ]:





# In[22]:


correlaciones_objetivo_mat = df_por_ind_mat.corrwith(variable_dependiente_mat)
correlaciones_objetivo_mat


# In[23]:


correlaciones_ordenadas_mat = correlaciones_objetivo_mat.reindex(correlaciones_objetivo_mat.abs().sort_values(ascending=False).index)
correlaciones_ordenadas_por = correlaciones_objetivo_por.reindex(correlaciones_objetivo_por.abs().sort_values(ascending=False).index)


# In[24]:


plt.figure(figsize=(6, 12))  # Figura alta y angosta


# In[25]:


correlaciones_matrix_mat = correlaciones_ordenadas_mat.values.reshape(-1, 1)
correlaciones_matrix_por = correlaciones_ordenadas_por.values.reshape(-1, 1)


# In[26]:


sns.heatmap(correlaciones_matrix_mat,
            annot=True,                                    # Mostrar números
            fmt='.3f',                                     # 3 decimales
            cmap='RdBu_r',                                # Rojo-azul
            center=0,                                      # Centrar en 0
            yticklabels=correlaciones_ordenadas_mat.index,     # Nombres de variables en Y
            xticklabels=[variable_dependiente_mat],        # Variable dependiente en X
            cbar_kws={'label': 'Correlación'})

plt.title(f'Correlaciones con {variable_dependiente_mat}')
plt.xlabel('Variable Dependiente')
plt.ylabel('Variables Predictoras')
plt.tight_layout()
plt.show()


# In[27]:


sns.heatmap(correlaciones_matrix_por,
            annot=True,                                    # Mostrar números
            fmt='.3f',                                     # 3 decimales
            cmap='RdBu_r',                                # Rojo-azul
            center=0,                                      # Centrar en 0
            yticklabels=correlaciones_ordenadas_por.index,     # Nombres de variables en Y
            xticklabels=[variable_dependiente_por],        # Variable dependiente en X
            cbar_kws={'label': 'Correlación'})

plt.title(f'Correlaciones con {variable_dependiente_por}')
plt.xlabel('Variable Dependiente')
plt.ylabel('Variables Predictoras')
plt.tight_layout()
plt.show()


# In[39]:


x_mat = df_dummies_mat_ind 
x_por = df_dummies_por_ind 


# In[43]:


x_por.columns


# In[44]:


x_por = x_por.drop(['G2','G1'], axis=1)


# In[32]:


y_mat = variable_dependiente_mat
y_por = variable_dependiente_por


# In[47]:


x_mat = x_mat.astype(int)
y_mat = y_mat.astype(int)


# In[50]:





# In[48]:


x_por = x_por.astype(int)
y_por = y_por.astype(int)


# In[51]:


import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor
from sklearn.metrics import mean_absolute_error, mean_squared_error


# In[52]:


X_with_const_por = sm.add_constant(x_por)
X_with_const_mat = sm.add_constant(x_mat)


# In[59]:


X_with_const_por.shape


# In[60]:


y_por.shape


# In[55]:


modelo_mat = sm.OLS(y_mat, X_with_const_mat)


resultado_mat = modelo_mat.fit()
y_pred_mat = resultado_mat.predict(X_with_const_mat)
r2_mat = resultado_mat.rsquared
r2_adj_mat = resultado_mat.rsquared_adj
mae_mat = mean_absolute_error(y_mat, y_pred_mat)
rmse_mat = np.sqrt(mean_squared_error(y_mat, y_pred_mat))
mse_mat = mean_squared_error(y_mat, y_pred_mat)

print("\n=== MÉTRICAS DEL MODELO ===")
print(f"R²:                {r2_mat:.4f}")
print(f"R² Ajustado:       {r2_adj_mat:.4f}")
print(f"MAE:               {mae_mat:.4f}")
print(f"RMSE:              {rmse_mat:.4f}")
print(f"MSE:               {mse_mat:.4f}")
print(f"AIC:               {resultado_mat.aic:.2f}")
print(f"BIC:               {resultado_mat.bic:.2f}")


# In[56]:


print(resultado_mat.summary())


# In[61]:


modelo_por = sm.OLS(y_por, X_with_const_por)


resultado_por = modelo_por.fit()
y_pred_por = resultado_por.predict(X_with_const_por)
r2_por = resultado_por.rsquared
r2_adj_por = resultado_por.rsquared_adj
mae_por = mean_absolute_error(y_por, y_pred_por)
rmse_por = np.sqrt(mean_squared_error(y_por, y_pred_por))
mse_por = mean_squared_error(y_por, y_pred_por)

print("\n=== MÉTRICAS DEL MODELO ===")
print(f"R²:                {r2_mat:.4f}")
print(f"R² Ajustado:       {r2_adj_mat:.4f}")
print(f"MAE:               {mae_mat:.4f}")
print(f"RMSE:              {rmse_mat:.4f}")
print(f"MSE:               {mse_mat:.4f}")
print(f"AIC:               {resultado_mat.aic:.2f}")
print(f"BIC:               {resultado_mat.bic:.2f}")


# In[62]:


print(resultado_por.summary())

