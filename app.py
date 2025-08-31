import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Função para selecionar a quantidade de linhas do dataframe
def mostra_qtd_linhas(dataframe):
    qtd_linhas = st.sidebar.slider('Selecione a quantidade de linhas que deseja mostrar na tabela', 
                                   min_value = 1, max_value = len(dataframe), step = 1)
    st.write(dataframe.head(qtd_linhas).style.format(subset = ['Valor'], precision = 2, thousands = '.', decimal = ','))
                                                                        # alternativa: formatter = '{:.2f}'

# Função para criar o gráfico
def plot_estoque(dataframe, categoria):
    dados_plot = dataframe.query('Categoria == @categoria')
    fig, ax = plt.subplots(figsize = (8,6))
    ax = sns.barplot(data = dados_plot, x = 'Produto', y = 'Quantidade', hue = 'Produto')
    ax.set_title(f'Quantidade em estoque de produtos de {categoria}', fontsize = 16)
    ax.set_xlabel('Produto', fontsize = 12)
    ax.set_ylabel('Quantidade', fontsize = 12)
    ax.tick_params(rotation = 20, axis = 'x')
    return fig

# Importando os dados
dados = pd.read_csv('estoque.csv')

st.title('Análise de estoque\n')
st.write(
    'Neste projeto, vamos analisar a quantidade de produtos em estoque por categoria, '
    'utilizando uma base de dados de produtos de supermercado.'
)

# Filtros para a tabela
checkbox_mostrar_tabela = st.sidebar.checkbox('Mostrar tabela')
if checkbox_mostrar_tabela:
    st.sidebar.markdown('## Filtro para a tabela')
    categorias = list(dados['Categoria'].unique())
    categorias.append('Todas')

    categoria = st.sidebar.selectbox('Selecione a categoria para apresentar na tabela', options = categorias)
    
    if categoria != 'Todas':
        df_categoria = dados.query('Categoria == @categoria')
        mostra_qtd_linhas(df_categoria)
    else:
        mostra_qtd_linhas(dados)

# Filtro para o gráfico
st.sidebar.markdown('## Filtro para o gráfico')

categoria_grafico = st.sidebar.selectbox('Selecione a categoria para apresentar no gráfico', options = dados['Categoria'].unique())
figura = plot_estoque(dados, categoria_grafico)
st.pyplot(figura)
