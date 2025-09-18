"""
Interactive dashboard for financial data analysis
"""
import dash
from dash import dcc, html, Input, Output, dash_table
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import dash_bootstrap_components as dbc

class FinancialDashboard:
    """Interactive dashboard for financial data visualization"""
    
    def __init__(self):
        self.app = dash.Dash(__name__, external_stylesheets=[dbc.themes.DARKLY])
        self.setup_layout()
        self.setup_callbacks()
    
    def setup_layout(self):
        """Setup dashboard layout"""
        self.app.layout = dbc.Container([
            dbc.Row([
                dbc.Col([
                    html.H1("Financial Data Analytics Dashboard", 
                           className="text-center mb-4", 
                           style={"color": "#00bfff", "fontWeight": "bold"}),
                    html.P("Real-time financial transaction monitoring and analysis",
                          className="text-center mb-4",
                          style={"color": "#b0c4de"})
                ])
            ], style={"backgroundColor": "#1a1a1a", "padding": "20px", "borderRadius": "10px", "marginBottom": "20px"}),
            
            # Key Metrics Row
            dbc.Row([
                dbc.Col([
                    dbc.Card([
                        dbc.CardBody([
                            html.H4("Total Transactions", className="card-title", style={"color": "#00bfff"}),
                            html.H2(id="total-transactions", style={"color": "#87ceeb", "fontWeight": "bold"})
                        ])
                    ], style={"backgroundColor": "#2d2d2d", "border": "1px solid #00bfff"})
                ], width=3),
                dbc.Col([
                    dbc.Card([
                        dbc.CardBody([
                            html.H4("Total Volume", className="card-title", style={"color": "#00bfff"}),
                            html.H2(id="total-volume", style={"color": "#32cd32", "fontWeight": "bold"})
                        ])
                    ], style={"backgroundColor": "#2d2d2d", "border": "1px solid #00bfff"})
                ], width=3),
                dbc.Col([
                    dbc.Card([
                        dbc.CardBody([
                            html.H4("Fraud Alerts", className="card-title", style={"color": "#00bfff"}),
                            html.H2(id="fraud-alerts", style={"color": "#ff6b6b", "fontWeight": "bold"})
                        ])
                    ], style={"backgroundColor": "#2d2d2d", "border": "1px solid #00bfff"})
                ], width=3),
                dbc.Col([
                    dbc.Card([
                        dbc.CardBody([
                            html.H4("Avg Transaction", className="card-title", style={"color": "#00bfff"}),
                            html.H2(id="avg-transaction", style={"color": "#87ceeb", "fontWeight": "bold"})
                        ])
                    ], style={"backgroundColor": "#2d2d2d", "border": "1px solid #00bfff"})
                ], width=3)
            ], className="mb-4"),
            
            # Filters Row
            dbc.Row([
                dbc.Col([
                    html.Label("Date Range:", style={"color": "#00bfff", "fontWeight": "bold"}),
                    dcc.DatePickerRange(
                        id='date-picker-range',
                        start_date=datetime.now() - timedelta(days=30),
                        end_date=datetime.now(),
                        display_format='YYYY-MM-DD',
                        style={"backgroundColor": "#2d2d2d", "color": "#ffffff"}
                    )
                ], width=3),
                dbc.Col([
                    html.Label("Merchant Category:", style={"color": "#00bfff", "fontWeight": "bold"}),
                    dcc.Dropdown(
                        id='merchant-category-filter',
                        options=[
                            {'label': 'All Categories', 'value': 'all'},
                            {'label': 'Grocery', 'value': 'grocery'},
                            {'label': 'Gas Station', 'value': 'gas_station'},
                            {'label': 'Restaurant', 'value': 'restaurant'},
                            {'label': 'Retail', 'value': 'retail'},
                            {'label': 'Online', 'value': 'online'},
                            {'label': 'Pharmacy', 'value': 'pharmacy'},
                            {'label': 'Entertainment', 'value': 'entertainment'},
                            {'label': 'Travel', 'value': 'travel'},
                            {'label': 'Utilities', 'value': 'utilities'},
                            {'label': 'Other', 'value': 'other'}
                        ],
                        value='all',
                        style={"backgroundColor": "#2d2d2d"}
                    )
                ], width=3),
                dbc.Col([
                    html.Label("Currency:", style={"color": "#00bfff", "fontWeight": "bold"}),
                    dcc.Dropdown(
                        id='currency-filter',
                        options=[
                            {'label': 'All Currencies', 'value': 'all'},
                            {'label': 'USD', 'value': 'USD'},
                            {'label': 'EUR', 'value': 'EUR'},
                            {'label': 'GBP', 'value': 'GBP'},
                            {'label': 'JPY', 'value': 'JPY'},
                            {'label': 'CAD', 'value': 'CAD'},
                            {'label': 'AUD', 'value': 'AUD'}
                        ],
                        value='all',
                        style={"backgroundColor": "#2d2d2d"}
                    )
                ], width=3),
                dbc.Col([
                    html.Label("Risk Level:", style={"color": "#00bfff", "fontWeight": "bold"}),
                    dcc.Dropdown(
                        id='risk-level-filter',
                        options=[
                            {'label': 'All Risk Levels', 'value': 'all'},
                            {'label': 'Low Risk', 'value': 'low'},
                            {'label': 'Medium Risk', 'value': 'medium'},
                            {'label': 'High Risk', 'value': 'high'}
                        ],
                        value='all',
                        style={"backgroundColor": "#2d2d2d"}
                    )
                ], width=3)
            ], className="mb-4", style={"backgroundColor": "#1a1a1a", "padding": "15px", "borderRadius": "10px", "marginBottom": "20px"}),
            
            # Charts Row
            dbc.Row([
                dbc.Col([
                    dbc.Card([
                        dbc.CardHeader("Transaction Volume Over Time", style={"backgroundColor": "#2d2d2d", "color": "#00bfff", "fontWeight": "bold"}),
                        dbc.CardBody([
                            dcc.Graph(id='volume-timeline')
                        ], style={"backgroundColor": "#1a1a1a"})
                    ], style={"backgroundColor": "#2d2d2d", "border": "1px solid #00bfff"})
                ], width=6),
                dbc.Col([
                    dbc.Card([
                        dbc.CardHeader("Transactions by Category", style={"backgroundColor": "#2d2d2d", "color": "#00bfff", "fontWeight": "bold"}),
                        dbc.CardBody([
                            dcc.Graph(id='category-pie')
                        ], style={"backgroundColor": "#1a1a1a"})
                    ], style={"backgroundColor": "#2d2d2d", "border": "1px solid #00bfff"})
                ], width=6)
            ], className="mb-4"),
            
            dbc.Row([
                dbc.Col([
                    dbc.Card([
                        dbc.CardHeader("Transaction Amount Distribution", style={"backgroundColor": "#2d2d2d", "color": "#00bfff", "fontWeight": "bold"}),
                        dbc.CardBody([
                            dcc.Graph(id='amount-histogram')
                        ], style={"backgroundColor": "#1a1a1a"})
                    ], style={"backgroundColor": "#2d2d2d", "border": "1px solid #00bfff"})
                ], width=6),
                dbc.Col([
                    dbc.Card([
                        dbc.CardHeader("Fraud Risk Analysis", style={"backgroundColor": "#2d2d2d", "color": "#00bfff", "fontWeight": "bold"}),
                        dbc.CardBody([
                            dcc.Graph(id='fraud-analysis')
                        ], style={"backgroundColor": "#1a1a1a"})
                    ], style={"backgroundColor": "#2d2d2d", "border": "1px solid #00bfff"})
                ], width=6)
            ], className="mb-4"),
            
            # Data Tables Row
            dbc.Row([
                dbc.Col([
                    dbc.Card([
                        dbc.CardHeader("Recent Transactions", style={"backgroundColor": "#2d2d2d", "color": "#00bfff", "fontWeight": "bold"}),
                        dbc.CardBody([
                            dash_table.DataTable(
                                id='transactions-table',
                                columns=[
                                    {"name": "Transaction ID", "id": "transaction_id"},
                                    {"name": "Customer ID", "id": "customer_id"},
                                    {"name": "Amount", "id": "amount", "type": "numeric", "format": {"specifier": ",.2f"}},
                                    {"name": "Currency", "id": "currency"},
                                    {"name": "Category", "id": "merchant_category"},
                                    {"name": "Date", "id": "transaction_date"},
                                    {"name": "Status", "id": "status"}
                                ],
                                style_cell={'textAlign': 'left', 'backgroundColor': '#1a1a1a', 'color': '#ffffff'},
                                style_header={'backgroundColor': '#00bfff', 'fontWeight': 'bold', 'color': '#000000'},
                                style_data={'backgroundColor': '#2d2d2d', 'color': '#ffffff'},
                                page_size=10,
                                sort_action="native"
                            )
                        ], style={"backgroundColor": "#1a1a1a"})
                    ], style={"backgroundColor": "#2d2d2d", "border": "1px solid #00bfff"})
                ], width=12)
            ], className="mb-4"),
            
            dbc.Row([
                dbc.Col([
                    dbc.Card([
                        dbc.CardHeader("Fraud Alerts", style={"backgroundColor": "#2d2d2d", "color": "#00bfff", "fontWeight": "bold"}),
                        dbc.CardBody([
                            dash_table.DataTable(
                                id='fraud-alerts-table',
                                columns=[
                                    {"name": "Alert ID", "id": "alert_id"},
                                    {"name": "Transaction ID", "id": "transaction_id"},
                                    {"name": "Customer ID", "id": "customer_id"},
                                    {"name": "Risk Score", "id": "risk_score", "type": "numeric", "format": {"specifier": ".2f"}},
                                    {"name": "Alert Type", "id": "alert_type"},
                                    {"name": "Description", "id": "description"},
                                    {"name": "Created At", "id": "created_at"}
                                ],
                                style_cell={'textAlign': 'left', 'backgroundColor': '#1a1a1a', 'color': '#ffffff'},
                                style_header={'backgroundColor': '#00bfff', 'fontWeight': 'bold', 'color': '#000000'},
                                style_data={'backgroundColor': '#2d2d2d', 'color': '#ffffff'},
                                style_data_conditional=[
                                    {
                                        'if': {'filter_query': '{risk_score} > 0.7'},
                                        'backgroundColor': '#ff6b6b',
                                        'color': '#ffffff',
                                    }
                                ],
                                page_size=10,
                                sort_action="native"
                            )
                        ], style={"backgroundColor": "#1a1a1a"})
                    ], style={"backgroundColor": "#2d2d2d", "border": "1px solid #00bfff"})
                ], width=12)
            ])
            
        ], fluid=True)
    
    def setup_callbacks(self):
        """Setup dashboard callbacks"""
        
        @self.app.callback(
            [Output('total-transactions', 'children'),
             Output('total-volume', 'children'),
             Output('fraud-alerts', 'children'),
             Output('avg-transaction', 'children')],
            [Input('date-picker-range', 'start_date'),
             Input('date-picker-range', 'end_date'),
             Input('merchant-category-filter', 'value'),
             Input('currency-filter', 'value'),
             Input('risk-level-filter', 'value')]
        )
        def update_metrics(start_date, end_date, category, currency, risk_level):
            """Update key metrics based on filters"""
            try:
                # Load and filter data
                df = self.load_and_filter_data(start_date, end_date, category, currency, risk_level)
                
                total_transactions = len(df)
                total_volume = f"${df['amount'].sum():,.2f}"
                avg_transaction = f"${df['amount'].mean():,.2f}"
                
                # Load fraud alerts
                try:
                    fraud_df = pd.read_csv('data/processed/fraud_alerts.csv')
                    fraud_count = len(fraud_df)
                except:
                    fraud_count = 0
                
                return total_transactions, total_volume, fraud_count, avg_transaction
                
            except Exception as e:
                return "Error", "Error", "Error", "Error"
        
        @self.app.callback(
            Output('volume-timeline', 'figure'),
            [Input('date-picker-range', 'start_date'),
             Input('date-picker-range', 'end_date'),
             Input('merchant-category-filter', 'value'),
             Input('currency-filter', 'value')]
        )
        def update_volume_timeline(start_date, end_date, category, currency):
            """Update transaction volume timeline"""
            try:
                df = self.load_and_filter_data(start_date, end_date, category, currency, 'all')
                
                # Group by date
                daily_volume = df.groupby(df['transaction_date'].dt.date)['amount'].sum().reset_index()
                
                fig = px.line(daily_volume, x='transaction_date', y='amount',
                             title='Daily Transaction Volume',
                             labels={'amount': 'Volume ($)', 'transaction_date': 'Date'},
                             color_discrete_sequence=['#00bfff'])
                
                fig.update_layout(
                    showlegend=False,
                    plot_bgcolor='#1a1a1a',
                    paper_bgcolor='#1a1a1a',
                    font_color='#ffffff',
                    title_font_color='#00bfff'
                )
                return fig
                
            except Exception as e:
                return go.Figure()
        
        @self.app.callback(
            Output('category-pie', 'figure'),
            [Input('date-picker-range', 'start_date'),
             Input('date-picker-range', 'end_date'),
             Input('currency-filter', 'value')]
        )
        def update_category_pie(start_date, end_date, currency):
            """Update category distribution pie chart"""
            try:
                df = self.load_and_filter_data(start_date, end_date, 'all', currency, 'all')
                
                category_counts = df['merchant_category'].value_counts()
                
                fig = px.pie(values=category_counts.values, names=category_counts.index,
                            title='Transactions by Category',
                            color_discrete_sequence=px.colors.qualitative.Set3)
                
                fig.update_layout(
                    plot_bgcolor='#1a1a1a',
                    paper_bgcolor='#1a1a1a',
                    font_color='#ffffff',
                    title_font_color='#00bfff'
                )
                
                return fig
                
            except Exception as e:
                return go.Figure()
        
        @self.app.callback(
            Output('amount-histogram', 'figure'),
            [Input('date-picker-range', 'start_date'),
             Input('date-picker-range', 'end_date'),
             Input('merchant-category-filter', 'value'),
             Input('currency-filter', 'value')]
        )
        def update_amount_histogram(start_date, end_date, category, currency):
            """Update transaction amount histogram"""
            try:
                df = self.load_and_filter_data(start_date, end_date, category, currency, 'all')
                
                fig = px.histogram(df, x='amount', nbins=50,
                                 title='Transaction Amount Distribution',
                                 labels={'amount': 'Amount ($)', 'count': 'Frequency'},
                                 color_discrete_sequence=['#00bfff'])
                
                fig.update_layout(
                    plot_bgcolor='#1a1a1a',
                    paper_bgcolor='#1a1a1a',
                    font_color='#ffffff',
                    title_font_color='#00bfff'
                )
                
                return fig
                
            except Exception as e:
                return go.Figure()
        
        @self.app.callback(
            Output('fraud-analysis', 'figure'),
            [Input('date-picker-range', 'start_date'),
             Input('date-picker-range', 'end_date')]
        )
        def update_fraud_analysis(start_date, end_date):
            """Update fraud risk analysis"""
            try:
                # Load fraud alerts
                fraud_df = pd.read_csv('data/processed/fraud_alerts.csv')
                
                # Group by alert type
                alert_counts = fraud_df['alert_type'].value_counts()
                
                fig = px.bar(x=alert_counts.index, y=alert_counts.values,
                           title='Fraud Alerts by Type',
                           labels={'x': 'Alert Type', 'y': 'Count'},
                           color_discrete_sequence=['#ff6b6b'])
                
                fig.update_layout(
                    plot_bgcolor='#1a1a1a',
                    paper_bgcolor='#1a1a1a',
                    font_color='#ffffff',
                    title_font_color='#00bfff'
                )
                
                return fig
                
            except Exception as e:
                return go.Figure()
        
        @self.app.callback(
            Output('transactions-table', 'data'),
            [Input('date-picker-range', 'start_date'),
             Input('date-picker-range', 'end_date'),
             Input('merchant-category-filter', 'value'),
             Input('currency-filter', 'value'),
             Input('risk-level-filter', 'value')]
        )
        def update_transactions_table(start_date, end_date, category, currency, risk_level):
            """Update transactions table"""
            try:
                df = self.load_and_filter_data(start_date, end_date, category, currency, risk_level)
                
                # Select and format columns
                display_df = df[['transaction_id', 'customer_id', 'amount', 'currency', 
                               'merchant_category', 'transaction_date', 'status']].copy()
                
                # Format date
                display_df['transaction_date'] = pd.to_datetime(display_df['transaction_date']).dt.strftime('%Y-%m-%d %H:%M')
                
                return display_df.to_dict('records')
                
            except Exception as e:
                return []
        
        @self.app.callback(
            Output('fraud-alerts-table', 'data'),
            [Input('date-picker-range', 'start_date'),
             Input('date-picker-range', 'end_date')]
        )
        def update_fraud_alerts_table(start_date, end_date):
            """Update fraud alerts table"""
            try:
                fraud_df = pd.read_csv('data/processed/fraud_alerts.csv')
                
                # Filter by date if needed
                fraud_df['created_at'] = pd.to_datetime(fraud_df['created_at'])
                if start_date and end_date:
                    start_date = pd.to_datetime(start_date)
                    end_date = pd.to_datetime(end_date)
                    fraud_df = fraud_df[(fraud_df['created_at'] >= start_date) & 
                                       (fraud_df['created_at'] <= end_date)]
                
                # Format date
                fraud_df['created_at'] = fraud_df['created_at'].dt.strftime('%Y-%m-%d %H:%M')
                
                return fraud_df.to_dict('records')
                
            except Exception as e:
                return []
    
    def load_and_filter_data(self, start_date, end_date, category, currency, risk_level):
        """Load and filter transaction data"""
        try:
            # Load processed transactions
            df = pd.read_csv('data/processed/transactions_processed.csv')
            df['transaction_date'] = pd.to_datetime(df['transaction_date'])
            
            # Apply date filter
            if start_date and end_date:
                start_date = pd.to_datetime(start_date)
                end_date = pd.to_datetime(end_date)
                df = df[(df['transaction_date'] >= start_date) & 
                       (df['transaction_date'] <= end_date)]
            
            # Apply category filter
            if category != 'all':
                df = df[df['merchant_category'] == category]
            
            # Apply currency filter
            if currency != 'all':
                df = df[df['currency'] == currency]
            
            # Apply risk level filter by joining with customer data
            if risk_level != 'all':
                try:
                    customers_df = pd.read_csv('data/processed/customers_processed.csv')
                    # Join transactions with customer data to get risk level
                    df = df.merge(customers_df[['customer_id', 'risk_level']], 
                                on='customer_id', how='left')
                    # Filter by risk level
                    df = df[df['risk_level'] == risk_level]
                    # Drop the risk_level column to avoid confusion
                    df = df.drop('risk_level', axis=1)
                except Exception as e:
                    # If customer data is not available, skip risk level filter
                    pass
            
            return df
            
        except Exception as e:
            return pd.DataFrame()
    
    def run(self, debug=True, port=8050):
        """Run the dashboard"""
        self.app.run(debug=debug, port=port)

def main():
    """Run the financial dashboard"""
    dashboard = FinancialDashboard()
    print("Starting Financial Data Dashboard...")
    print("Dashboard will be available at: http://localhost:8050")
    dashboard.run()

if __name__ == "__main__":
    main()
