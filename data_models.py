"""
Data models for financial transaction processing
"""
from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime
from enum import Enum

class TransactionStatus(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

class MerchantCategory(str, Enum):
    GROCERY = "grocery"
    GAS_STATION = "gas_station"
    RESTAURANT = "restaurant"
    RETAIL = "retail"
    ONLINE = "online"
    PHARMACY = "pharmacy"
    ENTERTAINMENT = "entertainment"
    TRAVEL = "travel"
    UTILITIES = "utilities"
    OTHER = "other"

class Transaction(BaseModel):
    """Financial transaction data model"""
    transaction_id: str = Field(..., description="Unique transaction identifier")
    customer_id: str = Field(..., description="Customer identifier")
    merchant_id: str = Field(..., description="Merchant identifier")
    amount: float = Field(..., gt=0, description="Transaction amount")
    currency: str = Field(..., description="Transaction currency")
    merchant_category: MerchantCategory = Field(..., description="Merchant category")
    transaction_date: datetime = Field(..., description="Transaction timestamp")
    status: TransactionStatus = Field(default=TransactionStatus.PENDING, description="Transaction status")
    location: Optional[str] = Field(None, description="Transaction location")
    device_id: Optional[str] = Field(None, description="Device used for transaction")
    
    @validator('amount')
    def validate_amount(cls, v):
        if v <= 0:
            raise ValueError('Amount must be positive')
        if v > 100000:
            raise ValueError('Amount exceeds maximum limit')
        return round(v, 2)
    
    @validator('currency')
    def validate_currency(cls, v):
        valid_currencies = ['USD', 'EUR', 'GBP', 'JPY', 'CAD', 'AUD']
        if v.upper() not in valid_currencies:
            raise ValueError(f'Currency must be one of: {valid_currencies}')
        return v.upper()

class Customer(BaseModel):
    """Customer data model"""
    customer_id: str = Field(..., description="Unique customer identifier")
    first_name: str = Field(..., description="Customer first name")
    last_name: str = Field(..., description="Customer last name")
    email: str = Field(..., description="Customer email")
    phone: Optional[str] = Field(None, description="Customer phone number")
    registration_date: datetime = Field(..., description="Customer registration date")
    credit_score: Optional[int] = Field(None, ge=300, le=850, description="Customer credit score")
    annual_income: Optional[float] = Field(None, gt=0, description="Annual income")
    risk_level: str = Field(default="medium", description="Risk assessment level")

class Merchant(BaseModel):
    """Merchant data model"""
    merchant_id: str = Field(..., description="Unique merchant identifier")
    merchant_name: str = Field(..., description="Merchant business name")
    category: MerchantCategory = Field(..., description="Merchant category")
    location: str = Field(..., description="Merchant location")
    registration_date: datetime = Field(..., description="Merchant registration date")
    monthly_volume: Optional[float] = Field(None, gt=0, description="Average monthly transaction volume")
    risk_score: float = Field(default=0.5, ge=0, le=1, description="Merchant risk score")

class FraudAlert(BaseModel):
    """Fraud detection alert model"""
    alert_id: str = Field(..., description="Unique alert identifier")
    transaction_id: str = Field(..., description="Associated transaction ID")
    customer_id: str = Field(..., description="Associated customer ID")
    risk_score: float = Field(..., ge=0, le=1, description="Risk score (0-1)")
    alert_type: str = Field(..., description="Type of fraud alert")
    description: str = Field(..., description="Alert description")
    created_at: datetime = Field(default_factory=datetime.now, description="Alert creation time")
    status: str = Field(default="open", description="Alert status")

class DataQualityReport(BaseModel):
    """Data quality monitoring report"""
    report_id: str = Field(..., description="Unique report identifier")
    table_name: str = Field(..., description="Name of the data table")
    total_records: int = Field(..., description="Total number of records")
    valid_records: int = Field(..., description="Number of valid records")
    invalid_records: int = Field(..., description="Number of invalid records")
    quality_score: float = Field(..., ge=0, le=1, description="Data quality score")
    issues: List[str] = Field(default_factory=list, description="List of data quality issues")
    generated_at: datetime = Field(default_factory=datetime.now, description="Report generation time")
