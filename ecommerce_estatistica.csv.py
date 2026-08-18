import dash
from dash import dcc, html, Input, Output
import plotly.express as px
import pandas as pd

# 1. Leitura do arquivo 'ecommerce_estatistica.csv' dentro de um DataFrame Python
df = pd.read_csv('ecommerce_estatistica.csv')

# Removendo coluna de índice redundante, se existir
if 'Unnamed: 0' in df.columns:
    df.drop(columns=['Unnamed: 0'], inplace=True)

# 2. Inicialização da Aplicação Dash
app = dash.Dash(__name__, title="Dashboard E-commerce")

# Dynamic / Responsive Layout
app.layout = html.Div(style={
    'fontFamily': "'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    'backgroundColor': '#f8fafc',
    'padding': '24px',
    'minHeight': '100vh'
}, children=[

    # --- CABEÇALHO DA APLICAÇÃO ---
    html.Div(style={
        'backgroundColor': '#0f172a',
        'color': '#ffffff',
        'padding': '28px 32px',
        'borderRadius': '16px',
        'marginBottom': '24px',
        'boxShadow': '0 10px 15px -3px rgba(0, 0, 0, 0.1)'
    }, children=[
        html.H1("Dashboard de Estatísticas do E-commerce", style={'margin': '0 0 8px 0', 'fontSize': '28px', 'fontWeight': '700'}),
        html.P("Visão analítica interativa de produtos, notas, preços, marcas e materiais", style={'margin': 0, 'color': '#94a3b8', 'fontSize': '15px'})
    ]),

    # --- CARTÕES DE KPI (INDICADORES CHAVE) ---
    html.Div(style={'display': 'flex', 'gap': '20px', 'marginBottom': '24px', 'flexWrap': 'wrap'}, children=[
        html.Div(style={'flex': '1', 'minWidth': '200px', 'backgroundColor': '#ffffff', 'padding': '20px', 'borderRadius': '12px', 'boxShadow': '0 1px 3px rgba(0,0,0,0.1)', 'borderLeft': '5px solid #2563eb'}, children=[
            html.H4("Total de Produtos", style={'margin': '0 0 6px 0', 'color': '#64748b', 'fontSize': '13px', 'textTransform': 'uppercase', 'letterSpacing': '0.5px'}),
            html.H2(f"{len(df):,}", style={'margin': 0, 'color': '#0f172a', 'fontSize': '26px', 'fontWeight': '700'})
        ]),
        html.Div(style={'flex': '1', 'minWidth': '200px', 'backgroundColor': '#ffffff', 'padding': '20px', 'borderRadius': '12px', 'boxShadow': '0 1px 3px rgba(0,0,0,0.1)', 'borderLeft': '5px solid #10b981'}, children=[
            html.H4("Preço Médio", style={'margin': '0 0 6px 0', 'color': '#64748b', 'fontSize': '13px', 'textTransform': 'uppercase', 'letterSpacing': '0.5px'}),
            html.H2(f"R$ {df['Preço'].mean():.2f}", style={'margin': 0, 'color': '#0f172a', 'fontSize': '26px', 'fontWeight': '700'})
        ]),
        html.Div(style={'flex': '1', 'minWidth': '200px', 'backgroundColor': '#ffffff', 'padding': '20px', 'borderRadius': '12px', 'boxShadow': '0 1px 3px rgba(0,0,0,0.1)', 'borderLeft': '5px solid #f59e0b'}, children=[
            html.H4("Nota Média", style={'margin': '0 0 6px 0', 'color': '#64748b', 'fontSize': '13px', 'textTransform': 'uppercase', 'letterSpacing': '0.5px'}),
            html.H2(f"{df['Nota'].mean():.2f} / 5.0", style={'margin': 0, 'color': '#0f172a', 'fontSize': '26px', 'fontWeight': '700'})
        ]),
        html.Div(style={'flex': '1', 'minWidth': '200px', 'backgroundColor': '#ffffff', 'padding': '20px', 'borderRadius': '12px', 'boxShadow': '0 1px 3px rgba(0,0,0,0.1)', 'borderLeft': '5px solid #8b5cf6'}, children=[
            html.H4("Desconto Médio", style={'margin': '0 0 6px 0', 'color': '#64748b', 'fontSize': '13px', 'textTransform': 'uppercase', 'letterSpacing': '0.5px'}),
            html.H2(f"{df['Desconto'].mean():.1f}%", style={'margin': 0, 'color': '#0f172a', 'fontSize': '26px', 'fontWeight': '700'})
        ])
    ]),

    # --- FILTROS INTERATIVOS ---
    html.Div(style={
        'backgroundColor': '#ffffff',
        'padding': '20px 24px',
        'borderRadius': '12px',
        'marginBottom': '24px',
        'boxShadow': '0 1px 3px rgba(0,0,0,0.1)',
        'display': 'flex',
        'gap': '24px',
        'flexWrap': 'wrap'
    }, children=[
        html.Div(style={'flex': '1', 'minWidth': '240px'}, children=[
            html.Label("Filtrar por Gênero:", style={'fontWeight': '600', 'marginBottom': '8px', 'display': 'block', 'color': '#334155'}),
            dcc.Dropdown(
                id='filtro-genero',
                options=[{'label': g, 'value': g} for g in sorted(df['Gênero'].dropna().unique())],
                multi=True,
                placeholder="Todos os Gêneros"
            )
        ]),
        html.Div(style={'flex': '1', 'minWidth': '240px'}, children=[
            html.Label("Filtrar por Temporada:", style={'fontWeight': '600', 'marginBottom': '8px', 'display': 'block', 'color': '#334155'}),
            dcc.Dropdown(
                id='filtro-temporada',
                options=[{'label': t, 'value': t} for t in sorted(df['Temporada'].dropna().unique())],
                multi=True,
                placeholder="Todas as Temporadas"
            )
        ])
    ]),

    # --- PAINEL DE GRÁFICOS (LINHA 1) ---
    html.Div(style={'display': 'flex', 'gap': '20px', 'marginBottom': '24px', 'flexWrap': 'wrap'}, children=[
        html.Div(style={'flex': '1', 'minWidth': '450px', 'backgroundColor': '#ffffff', 'padding': '16px', 'borderRadius': '12px', 'boxShadow': '0 1px 3px rgba(0,0,0,0.1)'}, children=[
            dcc.Graph(id='grafico-distribuicao-precos')
        ]),
        html.Div(style={'flex': '1', 'minWidth': '450px', 'backgroundColor': '#ffffff', 'padding': '16px', 'borderRadius': '12px', 'boxShadow': '0 1px 3px rgba(0,0,0,0.1)'}, children=[
            dcc.Graph(id='grafico-relacao-preco-nota')
        ])
    ]),

    # --- PAINEL DE GRÁFICOS (LINHA 2) ---
    html.Div(style={'display': 'flex', 'gap': '20px', 'marginBottom': '24px', 'flexWrap': 'wrap'}, children=[
        html.Div(style={'flex': '1', 'minWidth': '450px', 'backgroundColor': '#ffffff', 'padding': '16px', 'borderRadius': '12px', 'boxShadow': '0 1px 3px rgba(0,0,0,0.1)'}, children=[
            dcc.Graph(id='grafico-top-marcas')
        ]),
        html.Div(style={'flex': '1', 'minWidth': '450px', 'backgroundColor': '#ffffff', 'padding': '16px', 'borderRadius': '12px', 'boxShadow': '0 1px 3px rgba(0,0,0,0.1)'}, children=[
            dcc.Graph(id='grafico-materiais')
        ])
    ]),

    # --- PAINEL DE GRÁFICOS (LINHA 3) ---
    html.Div(style={'display': 'flex', 'gap': '20px', 'marginBottom': '24px', 'flexWrap': 'wrap'}, children=[
        html.Div(style={'flex': '1', 'minWidth': '450px', 'backgroundColor': '#ffffff', 'padding': '16px', 'borderRadius': '12px', 'boxShadow': '0 1px 3px rgba(0,0,0,0.1)'}, children=[
            dcc.Graph(id='grafico-desconto-nota')
        ]),
        html.Div(style={'flex': '1', 'minWidth': '450px', 'backgroundColor': '#ffffff', 'padding': '16px', 'borderRadius': '12px', 'boxShadow': '0 1px 3px rgba(0,0,0,0.1)'}, children=[
            dcc.Graph(id='grafico-genero-temporada')
        ])
    ])
])

# --- REGRAS DE INTERATIVIDADE (CALLBACKS) ---
@app.callback(
    [
        Output('grafico-distribuicao-precos', 'figure'),
        Output('grafico-relacao-preco-nota', 'figure'),
        Output('grafico-top-marcas', 'figure'),
        Output('grafico-materiais', 'figure'),
        Output('grafico-desconto-nota', 'figure'),
        Output('grafico-genero-temporada', 'figure')
    ],
    [
        Input('filtro-genero', 'value'),
        Input('filtro-temporada', 'value')
    ]
)
def atualizar_dashboard(generos_selecionados, temporadas_selecionadas):
    df_filtrado = df.copy()

    # Aplicação dos Filtros
    if generos_selecionados:
        df_filtrado = df_filtrado[df_filtrado['Gênero'].isin(generos_selecionados)]
    if temporadas_selecionadas:
        df_filtrado = df_filtrado[df_filtrado['Temporada'].isin(temporadas_selecionadas)]

    # 1. Histograma de Preços
    fig_precos = px.histogram(
        df_filtrado, x='Preço', nbins=30,
        title='<b>Distribuição dos Preços (R$)</b>',
        color_discrete_sequence=['#2563eb'],
        labels={'Preço': 'Preço (R$)', 'count': 'Quantidade'}
    )
    fig_precos.update_layout(template='plotly_white', margin=dict(l=40, r=40, t=50, b=40))

    # 2. Scatter Plot: Preço vs. Nota
    fig_preco_nota = px.scatter(
        df_filtrado, x='Preço', y='Nota', size='N_Avaliações', color='Gênero',
        hover_data=['Título', 'Marca'],
        title='<b>Preço vs. Nota do Produto</b> (Tamanho = N° Avaliações)',
        labels={'Preço': 'Preço (R$)', 'Nota': 'Nota (0 a 5)'}
    )
    fig_preco_nota.update_layout(template='plotly_white', margin=dict(l=40, r=40, t=50, b=40))

    # 3. Bar Chart: Top 10 Marcas
    top_marcas = df_filtrado['Marca'].value_counts().head(10).reset_index()
    top_marcas.columns = ['Marca', 'Contagem']
    fig_top_marcas = px.bar(
        top_marcas, x='Contagem', y='Marca', orientation='h',
        title='<b>Top 10 Marcas com Mais Produtos</b>',
        color='Contagem', color_continuous_scale='Viridis',
        labels={'Contagem': 'Total de Produtos', 'Marca': 'Marca'}
    )
    fig_top_marcas.update_layout(template='plotly_white', yaxis={'categoryorder': 'total ascending'}, margin=dict(l=40, r=40, t=50, b=40))

    # 4. Pie Chart: Composição de Materiais (Top 8)
    mat_counts = df_filtrado['Material'].value_counts().head(8).reset_index()
    mat_counts.columns = ['Material', 'Quantidade']
    fig_materiais = px.pie(
        mat_counts, values='Quantidade', names='Material',
        title='<b>Distribuição por Material (Top 8)</b>',
        hole=0.4
    )
    fig_materiais.update_layout(template='plotly_white', margin=dict(l=40, r=40, t=50, b=40))

    # 5. Boxplot: Desconto vs Nota
    fig_desconto = px.box(
        df_filtrado, x='Nota', y='Desconto',
        title='<b>Distribuição de Desconto (%) por Nota</b>',
        color_discrete_sequence=['#10b981'],
        labels={'Nota': 'Nota', 'Desconto': 'Desconto (%)'}
    )
    fig_desconto.update_layout(template='plotly_white', margin=dict(l=40, r=40, t=50, b=40))

    # 6. Bar Chart Agrupado: Temporada e Gênero
    gt_counts = df_filtrado.groupby(['Temporada', 'Gênero']).size().reset_index(name='Quantidade')
    fig_genero_temp = px.bar(
        gt_counts, x='Temporada', y='Quantidade', color='Gênero', barmode='group',
        title='<b>Produtos por Temporada e Gênero</b>',
        labels={'Quantidade': 'Total de Produtos', 'Temporada': 'Temporada'}
    )
    fig_genero_temp.update_layout(template='plotly_white', margin=dict(l=40, r=40, t=50, b=40))

    return fig_precos, fig_preco_nota, fig_top_marcas, fig_materiais, fig_desconto, fig_genero_temp

# --- EXECUÇÃO DO SERVIDOR ---
if __name__ == '__main__':
    app.run_server(debug=True)