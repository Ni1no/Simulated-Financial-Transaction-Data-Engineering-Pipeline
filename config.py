"""
Configuration settings for the financial data engineering project
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Database configurations
DATABASE_CONFIG = {
    'postgresql': {
        'host': os.getenv('POSTGRES_HOST', 'localhost'),
        'port': os.getenv('POSTGRES_PORT', '5432'),
        'database': os.getenv('POSTGRES_DB', 'financial_data'),
        'username': os.getenv('POSTGRES_USER', 'postgres'),
        'password': os.getenv('POSTGRES_PASSWORD', 'password')
    },
    'mongodb': {
        'host': os.getenv('MONGO_HOST', 'localhost'),
        'port': int(os.getenv('MONGO_PORT', '27017')),
        'database': os.getenv('MONGO_DB', 'financial_transactions'),
        'username': os.getenv('MONGO_USER', ''),
        'password': os.getenv('MONGO_PASSWORD', '')
    }
}

# Data processing configurations
BATCH_SIZE = 1000
MAX_RETRIES = 3
RETRY_DELAY = 5  # seconds

# File paths
DATA_DIR = 'data'
RAW_DATA_DIR = f'{DATA_DIR}/raw'
PROCESSED_DATA_DIR = f'{DATA_DIR}/processed'
LOGS_DIR = 'logs'

# API configurations
API_HOST = '0.0.0.0'
API_PORT = 8000

# Data quality thresholds
MIN_TRANSACTION_AMOUNT = 0.01
MAX_TRANSACTION_AMOUNT = 100000.00
VALID_CURRENCIES = ['USD', 'EUR', 'GBP', 'JPY', 'CAD', 'AUD']
VALID_MERCHANT_CATEGORIES = [
    'grocery', 'gas_station', 'restaurant', 'retail', 'online', 
    'pharmacy', 'entertainment', 'travel', 'utilities', 'other'
]
