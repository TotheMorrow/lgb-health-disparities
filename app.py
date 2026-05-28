import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go 
from dash import Dash, dcc, html, Input, Output

df = pd.read_csv("/Users/jdzhang/Desktop/python-projects/lgbtq-health-disparities/data/LLCP2024.csv")
df_oriented = df[df['orientation_label'].notna()].copy()

my_order = ['Bisexual', 'Something Else', 'Lesbian/Gay', 'Straight']
lgbtq_palette = {
  'Straight':"#A8A8A8",
  'Lesbian/Gay':"#E84393",
  'Bisexual':"#9B59B6",
  'Something Else':"#F4A460"
}

#precompute chart data
mental_health = (
  df_oriented.groupby('orientation_label')['MENTHLTH']
  .mean()
  .round(2)
  .reset_index()
)

#cost barrier
cost_pct = (
  df_oriented[df_oriented['MEDCOST1'].notna()]
  .groupby('orientation_label')['MEDCOST1']
  .apply(lambda x: (x==1).mean() * 100)
  .round(1)
  .reset_index()
)

#personal doctor
no_doc = (
  df_oriented[df_oriented['PERSDOC3'].notna()]
  .groupby('orientation_label')['PERSDOC3']
  .apply(lambda x: (x==3).mean()*100)
  .round(1)
  .reset_index()
)

#ever received hiv test
hiv_test_pct = (
  df_oriented[df_oriented['HIVTST7'].notna()]
  .groupby('orientation_label')['HIVTST7']
  .apply(lambda x: (x==1).mean() * 100)
  .round(1)
  .reset_index()
)

gen_health = (
  df_oriented[df_oriented['gen_health'].notna()]
  .groupby('orientation_label')['gen_health']
  .value_counts(normalize=True)
  .mul(100)
  .round(1)
  .rename('percentage')
  .reset_index()
)

#build chart functions
def make_bar_chart(data, x, y, title, yaxis_title, color_map, order):
  fig = px.bar(
    data, 
    x=x,
    y=y,
    color=x,
    color_discrete_map = color_map,
    category_orders = {x:order},
    title=title,
    text=y
  )
  fig.update_traces(
    texttemplate = '%{text:.1f}',
    textposition='outside'
  )
  fig.update_layout(
    yaxis_title=yaxis_title,
    xaxis_title='Sexual Orientation',
    showlegend=False,
    title_font_size=15,
    margin=dict(t=60, b=40),
    plot_bgcolor='white',
    yaxis=dict(gridcolor='#eeeeee')
  )
  return fig

def make_mental_health_chart():
  return make_bar_chart(
    mental_health,
    x='orientation_label',
    y='MENTHLTH',
    title = 'Mean Poor Mental Health Days (Past 30 Days)',
    yaxis_title = 'Mean Days',
    color_map=lgbtq_palette,
    order=my_order
  )

def make_med_cost_chart():
  return make_bar_chart(
    cost_pct,
    x='orientation_label',
    y='MEDCOST1',
    title="Couldn't See Doctor Due to Cost",
    yaxis_title='% Reporting Cost Barrier',
    color_map = lgbtq_palette,
    order=my_order
  )

def make_pers_doc_chart():
  return make_bar_chart(
    no_doc, 
    x='orientation_label',
    y='PERSDOC3',
    title='No Personal Doctor',
    yaxis_title="% With No Personal Doctor",
    color_map=lgbtq_palette,
    order=my_order
  )

def make_hiv_chart():
  return make_bar_chart(
    hiv_test_pct,
    x='orientation_label',
    y='HIVTST7',
    title='Ever Tested for HIV',
    yaxis_title="% Ever Tested",
    color_map=lgbtq_palette,
    order=my_order
  )

def make_gen_health_chart():
  gen_health_order=['Excellent', 'Very Good', 'Good', 'Fair', 'Poor']
  fig=px.bar(
    gen_health,
    x='orientation_label',
    y='percentage',
    color='gen_health',
    barmode='group',
    category_orders={
      'orientation_label':my_order,
      'gen_health':gen_health_order
    },
    color_discrete_sequence=px.colors.diverging.RdYlGn[::-1],
    title='General Health Rating Distribution'
  )
  fig.update_layout(
    yaxis_title='% Of Respondents',
    xaxis_title='Sexual Orientation',
    legend_title='General Health',
    title_font_size=15,
    margin=dict(t=60,b=40),
    plot_bgcolor='white',
    yaxis=dict(gridcolor='#eeeeee')
  )
  return fig

#app layout
app = Dash(__name__)
app.layout=html.Div([
  #header
  html.Div([
    html.H1('LGB+ Health Disparities Dashboard', style={'color':'white', 'margin':'0', 'fontSize':'28px'}),
    html.P(
      'Source: CDC Behavioral Risk Factor Surveillance System (BRFSS 2024)',
      style={
        'color':'#dddddd',
        'margin':'6px 0 0 0',
        'fontSize':'13px'
      }
    )
  ],
  style={
    'backgroundColor':'#2c2c2c',
    'padding':'24px 32px',
    'marginBottom':'24px'
  }),

  html.Div([
    html.Label('Filter by Metric:', style = {'fontWeight':'bold', 'marginBottom':'8px'}),
    dcc.Dropdown(
      id='metric-dropdown',
      options =[
        {'label':'Poor Mental Health Days', 'value':'mental_health'},
        {'label':'Cost Barrier to Care', 'value':'cost_barrier'},
        {'label':'Has No Personal Doctor', 'value':'pers_doc'},
        {'label':'Ever Tested for HIV', 'value':'hiv_test'},
        {'label':'General Health', 'value':'gen_health'}
      ],
      value='mental_health',
      clearable=False,
      style={'width':'320px'}
    )
  ],
  style = {
    'padding':'0 32px',
    'marginBottom':'24px'
  }),

  #main chart, updates on dropdown
  html.Div([dcc.Graph(id='main-chart', style={'height':'420px'})], style={'padding':'0 32px', 'marginBottom':'32px'}),

  #divider
  html.Hr(style = {'margin':'0 32px', 'borderColor':'#eeeeee'}),

  #summary stats row
  html.Div([
    html.H3('Key Findings', style={'marginBottom':'16px'}),
    html.Div(
      id='summary-stats',
      style={
        'display':'flex',
        'gap':'16px',
        'flexWrap':'wrap'
      })
  ], style = {'padding': '24px 32px'}),
],style = {'fontFamily':'Arial, sans-serif', 'backgroundColor':'#f9f9f9', 'minHeight': '100vh'})

#callbacks
@app.callback(
  Output('main-chart','figure'),
  Input('metric-dropdown', 'value')
)

def update_main_chart(metric):
  chart_map = {
    'mental_health': make_mental_health_chart,
    'cost_barrier': make_med_cost_chart,
    'pers_doc':make_pers_doc_chart,
    'hiv_test':make_hiv_chart,
    'gen_health':make_gen_health_chart
  }
  return chart_map[metric]()


@app.callback(
  Output('summary-stats','children'),
  Input('metric-dropdown', 'value')
)
def update_summary_stats(metric):
  stats = {
      'mental_health': [
          ('Bisexual', f"{mental_health[mental_health['orientation_label']=='Bisexual']['MENTHLTH'].values[0]:.1f} days", '#9B59B6'),
          ('Lesbian/Gay', f"{mental_health[mental_health['orientation_label']=='Lesbian/Gay']['MENTHLTH'].values[0]:.1f} days", '#E84393'),
          ('Straight', f"{mental_health[mental_health['orientation_label']=='Straight']['MENTHLTH'].values[0]:.1f} days", '#A8A8A8'),
      ],
      'cost_barrier': [
          ('Bisexual', f"{cost_pct[cost_pct['orientation_label']=='Bisexual']['MEDCOST1'].values[0]:.1f}%", '#9B59B6'),
          ('Lesbian/Gay', f"{cost_pct[cost_pct['orientation_label']=='Lesbian/Gay']['MEDCOST1'].values[0]:.1f}%", '#E84393'),
          ('Straight', f"{cost_pct[cost_pct['orientation_label']=='Straight']['MEDCOST1'].values[0]:.1f}%", '#A8A8A8'),
      ],
      'pers_doc': [
          ('Bisexual', f"{no_doc[no_doc['orientation_label']=='Bisexual']['PERSDOC3'].values[0]:.1f}%", '#9B59B6'),
          ('Lesbian/Gay', f"{no_doc[no_doc['orientation_label']=='Lesbian/Gay']['PERSDOC3'].values[0]:.1f}%", '#E84393'),
          ('Straight', f"{no_doc[no_doc['orientation_label']=='Straight']['PERSDOC3'].values[0]:.1f}%", '#A8A8A8'),
      ],
      'hiv_test': [
          ('Bisexual', f"{hiv_test_pct[hiv_test_pct['orientation_label']=='Bisexual']['HIVTST7'].values[0]:.1f}%", '#9B59B6'),
          ('Lesbian/Gay', f"{hiv_test_pct[hiv_test_pct['orientation_label']=='Lesbian/Gay']['HIVTST7'].values[0]:.1f}%", '#E84393'),
          ('Straight', f"{hiv_test_pct[hiv_test_pct['orientation_label']=='Straight']['HIVTST7'].values[0]:.1f}%", '#A8A8A8'),
      ],
      'gen_health': [
          ('Note', 'See chart for full distribution', '#555555'),
      ]
  }
  cards = []
  for label, value, color in stats[metric]:
    cards.append(html.Div([
            html.P(label, style={'margin': '0', 'fontSize': '13px', 'color': '#666'}),
            html.P(value, style={'margin': '4px 0 0 0', 'fontSize': '22px', 
                                  'fontWeight': 'bold', 'color': color})
        ], style={
            'backgroundColor': 'white',
            'border': f'2px solid {color}',
            'borderRadius': '8px',
            'padding': '16px 24px',
            'minWidth': '160px'
        }))
  return cards

if __name__=='__main__':
  app.run(debug=True)