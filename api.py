"""
FastAPI REST API for financial data access
"""
from fastapi import FastAPI, HTTPException, Query, Depends
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
import pandas as pd
import json
from datetime import datetime, timedelta
from pydantic import BaseModel
import uvicorn

from data_models import Transaction, Customer, Merchant, FraudAlert, DataQualityReport
from config import API_HOST, API_PORT

app = FastAPI(
    title="Financial Data API",
    description="REST API for financial transaction data access and analysis",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Response models
class TransactionResponse(BaseModel):
    transaction_id: str
    customer_id: str
    merchant_id: str
    amount: float
    currency: str
    merchant_category: str
    transaction_date: datetime
    status: str

class CustomerResponse(BaseModel):
    customer_id: str
    first_name: str
    last_name: str
    email: str
    credit_score: Optional[int]
    risk_level: str

class MerchantResponse(BaseModel):
    merchant_id: str
    merchant_name: str
    category: str
    location: str
    risk_score: float

class FraudAlertResponse(BaseModel):
    alert_id: str
    transaction_id: str
    customer_id: str
    risk_score: float
    alert_type: str
    description: str
    created_at: datetime

class AnalyticsResponse(BaseModel):
    total_transactions: int
    total_volume: float
    average_transaction: float
    fraud_alerts_count: int
    top_categories: List[dict]
    daily_volume: List[dict]

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Financial Data API",
        "version": "1.0.0",
        "endpoints": {
            "transactions": "/transactions",
            "customers": "/customers",
            "merchants": "/merchants",
            "fraud_alerts": "/fraud-alerts",
            "analytics": "/analytics"
        }
    }

@app.get("/transactions", response_model=List[TransactionResponse])
async def get_transactions(
    limit: int = Query(100, ge=1, le=1000),
    offset: int = Query(0, ge=0),
    customer_id: Optional[str] = None,
    merchant_id: Optional[str] = None,
    category: Optional[str] = None,
    currency: Optional[str] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None
):
    """Get transactions with optional filtering"""
    try:
        # Load transactions data
        df = pd.read_csv('data/processed/transactions_processed.csv')
        df['transaction_date'] = pd.to_datetime(df['transaction_date'])
        
        # Apply filters
        if customer_id:
            df = df[df['customer_id'] == customer_id]
        if merchant_id:
            df = df[df['merchant_id'] == merchant_id]
        if category:
            df = df[df['merchant_category'] == category]
        if currency:
            df = df[df['currency'] == currency]
        if start_date:
            df = df[df['transaction_date'] >= start_date]
        if end_date:
            df = df[df['transaction_date'] <= end_date]
        
        # Apply pagination
        df = df.iloc[offset:offset + limit]
        
        # Convert to response format
        transactions = []
        for _, row in df.iterrows():
            transaction = TransactionResponse(
                transaction_id=row['transaction_id'],
                customer_id=row['customer_id'],
                merchant_id=row['merchant_id'],
                amount=row['amount'],
                currency=row['currency'],
                merchant_category=row['merchant_category'],
                transaction_date=row['transaction_date'],
                status=row['status']
            )
            transactions.append(transaction)
        
        return transactions
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/transactions/{transaction_id}", response_model=TransactionResponse)
async def get_transaction(transaction_id: str):
    """Get a specific transaction by ID"""
    try:
        df = pd.read_csv('data/processed/transactions_processed.csv')
        transaction_data = df[df['transaction_id'] == transaction_id]
        
        if transaction_data.empty:
            raise HTTPException(status_code=404, detail="Transaction not found")
        
        row = transaction_data.iloc[0]
        return TransactionResponse(
            transaction_id=row['transaction_id'],
            customer_id=row['customer_id'],
            merchant_id=row['merchant_id'],
            amount=row['amount'],
            currency=row['currency'],
            merchant_category=row['merchant_category'],
            transaction_date=row['transaction_date'],
            status=row['status']
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/customers", response_model=List[CustomerResponse])
async def get_customers(
    limit: int = Query(100, ge=1, le=1000),
    offset: int = Query(0, ge=0),
    risk_level: Optional[str] = None
):
    """Get customers with optional filtering"""
    try:
        df = pd.read_csv('data/processed/customers_processed.csv')
        
        # Apply filters
        if risk_level:
            df = df[df['risk_level'] == risk_level]
        
        # Apply pagination
        df = df.iloc[offset:offset + limit]
        
        # Convert to response format
        customers = []
        for _, row in df.iterrows():
            customer = CustomerResponse(
                customer_id=row['customer_id'],
                first_name=row['first_name'],
                last_name=row['last_name'],
                email=row['email'],
                credit_score=row.get('credit_score'),
                risk_level=row['risk_level']
            )
            customers.append(customer)
        
        return customers
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/customers/{customer_id}", response_model=CustomerResponse)
async def get_customer(customer_id: str):
    """Get a specific customer by ID"""
    try:
        df = pd.read_csv('data/processed/customers_processed.csv')
        customer_data = df[df['customer_id'] == customer_id]
        
        if customer_data.empty:
            raise HTTPException(status_code=404, detail="Customer not found")
        
        row = customer_data.iloc[0]
        return CustomerResponse(
            customer_id=row['customer_id'],
            first_name=row['first_name'],
            last_name=row['last_name'],
            email=row['email'],
            credit_score=row.get('credit_score'),
            risk_level=row['risk_level']
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/merchants", response_model=List[MerchantResponse])
async def get_merchants(
    limit: int = Query(100, ge=1, le=1000),
    offset: int = Query(0, ge=0),
    category: Optional[str] = None
):
    """Get merchants with optional filtering"""
    try:
        df = pd.read_csv('data/processed/merchants_processed.csv')
        
        # Apply filters
        if category:
            df = df[df['category'] == category]
        
        # Apply pagination
        df = df.iloc[offset:offset + limit]
        
        # Convert to response format
        merchants = []
        for _, row in df.iterrows():
            merchant = MerchantResponse(
                merchant_id=row['merchant_id'],
                merchant_name=row['merchant_name'],
                category=row['category'],
                location=row['location'],
                risk_score=row['risk_score']
            )
            merchants.append(merchant)
        
        return merchants
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/fraud-alerts", response_model=List[FraudAlertResponse])
async def get_fraud_alerts(
    limit: int = Query(100, ge=1, le=1000),
    offset: int = Query(0, ge=0),
    alert_type: Optional[str] = None,
    min_risk_score: Optional[float] = None
):
    """Get fraud alerts with optional filtering"""
    try:
        df = pd.read_csv('data/processed/fraud_alerts.csv')
        df['created_at'] = pd.to_datetime(df['created_at'])
        
        # Apply filters
        if alert_type:
            df = df[df['alert_type'] == alert_type]
        if min_risk_score:
            df = df[df['risk_score'] >= min_risk_score]
        
        # Apply pagination
        df = df.iloc[offset:offset + limit]
        
        # Convert to response format
        alerts = []
        for _, row in df.iterrows():
            alert = FraudAlertResponse(
                alert_id=row['alert_id'],
                transaction_id=row['transaction_id'],
                customer_id=row['customer_id'],
                risk_score=row['risk_score'],
                alert_type=row['alert_type'],
                description=row['description'],
                created_at=row['created_at']
            )
            alerts.append(alert)
        
        return alerts
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/analytics", response_model=AnalyticsResponse)
async def get_analytics(
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None
):
    """Get analytics summary"""
    try:
        # Load transactions data
        df = pd.read_csv('data/processed/transactions_processed.csv')
        df['transaction_date'] = pd.to_datetime(df['transaction_date'])
        
        # Apply date filter
        if start_date and end_date:
            df = df[(df['transaction_date'] >= start_date) & 
                   (df['transaction_date'] <= end_date)]
        
        # Calculate metrics
        total_transactions = len(df)
        total_volume = df['amount'].sum()
        average_transaction = df['amount'].mean()
        
        # Top categories
        top_categories = df['merchant_category'].value_counts().head(5).to_dict()
        top_categories = [{"category": k, "count": v} for k, v in top_categories.items()]
        
        # Daily volume
        daily_volume = df.groupby(df['transaction_date'].dt.date)['amount'].sum().reset_index()
        daily_volume = [{"date": str(row['transaction_date']), "volume": row['amount']} 
                       for _, row in daily_volume.iterrows()]
        
        # Fraud alerts count
        try:
            fraud_df = pd.read_csv('data/processed/fraud_alerts.csv')
            fraud_alerts_count = len(fraud_df)
        except:
            fraud_alerts_count = 0
        
        return AnalyticsResponse(
            total_transactions=total_transactions,
            total_volume=total_volume,
            average_transaction=average_transaction,
            fraud_alerts_count=fraud_alerts_count,
            top_categories=top_categories,
            daily_volume=daily_volume
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now()}

def main():
    """Run the API server"""
    print("Starting Financial Data API...")
    print(f"API will be available at: http://{API_HOST}:{API_PORT}")
    print("API documentation available at: http://localhost:8000/docs")
    
    uvicorn.run(
        "api:app",
        host=API_HOST,
        port=API_PORT,
        reload=True
    )

if __name__ == "__main__":
    main()
