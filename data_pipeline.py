"""
Main data pipeline for processing financial transactions
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import logging
from loguru import logger
import os
import json

from data_models import Transaction, Customer, Merchant, FraudAlert, DataQualityReport
from config import DATA_DIR, RAW_DATA_DIR, PROCESSED_DATA_DIR, BATCH_SIZE

class FinancialDataPipeline:
    """Main data processing pipeline for financial transactions"""
    
    def __init__(self):
        self.setup_logging()
        self.setup_directories()
        
    def setup_logging(self):
        """Setup logging configuration"""
        logger.add(
            "logs/pipeline_{time}.log",
            rotation="1 day",
            retention="30 days",
            level="INFO",
            format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}"
        )
    
    def setup_directories(self):
        """Create necessary directories"""
        os.makedirs(RAW_DATA_DIR, exist_ok=True)
        os.makedirs(PROCESSED_DATA_DIR, exist_ok=True)
        os.makedirs("logs", exist_ok=True)
    
    def extract_data(self, file_path: str) -> pd.DataFrame:
        """Extract data from CSV or JSON files"""
        logger.info(f"Extracting data from {file_path}")
        
        try:
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path)
            elif file_path.endswith('.json'):
                df = pd.read_json(file_path)
            else:
                raise ValueError(f"Unsupported file format: {file_path}")
            
            logger.info(f"Successfully extracted {len(df)} records from {file_path}")
            return df
            
        except Exception as e:
            logger.error(f"Error extracting data from {file_path}: {str(e)}")
            raise
    
    def validate_data_quality(self, df: pd.DataFrame, table_name: str) -> DataQualityReport:
        """Validate data quality and generate report"""
        logger.info(f"Validating data quality for {table_name}")
        
        total_records = len(df)
        issues = []
        
        # Check for missing values
        missing_values = df.isnull().sum()
        for column, missing_count in missing_values.items():
            if missing_count > 0:
                issues.append(f"Column '{column}' has {missing_count} missing values")
        
        # Check for duplicate records
        duplicates = df.duplicated().sum()
        if duplicates > 0:
            issues.append(f"Found {duplicates} duplicate records")
        
        # Table-specific validations
        if table_name == "transactions":
            issues.extend(self._validate_transaction_data(df))
        elif table_name == "customers":
            issues.extend(self._validate_customer_data(df))
        elif table_name == "merchants":
            issues.extend(self._validate_merchant_data(df))
        
        valid_records = total_records - len(issues)
        quality_score = valid_records / total_records if total_records > 0 else 0
        
        report = DataQualityReport(
            report_id=f"DQ_{table_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            table_name=table_name,
            total_records=total_records,
            valid_records=valid_records,
            invalid_records=total_records - valid_records,
            quality_score=quality_score,
            issues=issues
        )
        
        logger.info(f"Data quality score for {table_name}: {quality_score:.2%}")
        return report
    
    def _validate_transaction_data(self, df: pd.DataFrame) -> List[str]:
        """Validate transaction-specific data"""
        issues = []
        
        # Check amount ranges
        if 'amount' in df.columns:
            invalid_amounts = df[(df['amount'] <= 0) | (df['amount'] > 100000)]
            if len(invalid_amounts) > 0:
                issues.append(f"Found {len(invalid_amounts)} transactions with invalid amounts")
        
        # Check currency codes
        if 'currency' in df.columns:
            valid_currencies = ['USD', 'EUR', 'GBP', 'JPY', 'CAD', 'AUD']
            invalid_currencies = df[~df['currency'].isin(valid_currencies)]
            if len(invalid_currencies) > 0:
                issues.append(f"Found {len(invalid_currencies)} transactions with invalid currencies")
        
        return issues
    
    def _validate_customer_data(self, df: pd.DataFrame) -> List[str]:
        """Validate customer-specific data"""
        issues = []
        
        # Check credit scores
        if 'credit_score' in df.columns:
            invalid_scores = df[(df['credit_score'] < 300) | (df['credit_score'] > 850)]
            if len(invalid_scores) > 0:
                issues.append(f"Found {len(invalid_scores)} customers with invalid credit scores")
        
        return issues
    
    def _validate_merchant_data(self, df: pd.DataFrame) -> List[str]:
        """Validate merchant-specific data"""
        issues = []
        
        # Check risk scores
        if 'risk_score' in df.columns:
            invalid_risk = df[(df['risk_score'] < 0) | (df['risk_score'] > 1)]
            if len(invalid_risk) > 0:
                issues.append(f"Found {len(invalid_risk)} merchants with invalid risk scores")
        
        return issues
    
    def transform_data(self, df: pd.DataFrame, table_name: str) -> pd.DataFrame:
        """Transform and clean data"""
        logger.info(f"Transforming data for {table_name}")
        
        # Create a copy to avoid modifying original
        transformed_df = df.copy()
        
        # Standard transformations
        if 'transaction_date' in transformed_df.columns:
            transformed_df['transaction_date'] = pd.to_datetime(transformed_df['transaction_date'])
            transformed_df['year'] = transformed_df['transaction_date'].dt.year
            transformed_df['month'] = transformed_df['transaction_date'].dt.month
            transformed_df['day_of_week'] = transformed_df['transaction_date'].dt.day_name()
            transformed_df['hour'] = transformed_df['transaction_date'].dt.hour
        
        if 'registration_date' in transformed_df.columns:
            transformed_df['registration_date'] = pd.to_datetime(transformed_df['registration_date'])
        
        # Table-specific transformations
        if table_name == "transactions":
            transformed_df = self._transform_transaction_data(transformed_df)
        elif table_name == "customers":
            transformed_df = self._transform_customer_data(transformed_df)
        elif table_name == "merchants":
            transformed_df = self._transform_merchant_data(transformed_df)
        
        logger.info(f"Transformation complete for {table_name}")
        return transformed_df
    
    def _transform_transaction_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Transform transaction data"""
        # Create transaction amount categories
        df['amount_category'] = pd.cut(
            df['amount'],
            bins=[0, 25, 100, 500, 1000, float('inf')],
            labels=['small', 'medium', 'large', 'very_large', 'huge']
        )
        
        # Create time-based features
        df['is_weekend'] = df['transaction_date'].dt.dayofweek >= 5
        df['is_night'] = (df['hour'] >= 22) | (df['hour'] <= 6)
        
        return df
    
    def _transform_customer_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Transform customer data"""
        # Create age groups based on registration date
        current_date = datetime.now()
        df['customer_age_days'] = (current_date - df['registration_date']).dt.days
        
        # Create income categories
        if 'annual_income' in df.columns:
            df['income_category'] = pd.cut(
                df['annual_income'],
                bins=[0, 50000, 100000, 200000, float('inf')],
                labels=['low', 'medium', 'high', 'very_high']
            )
        
        return df
    
    def _transform_merchant_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Transform merchant data"""
        # Create volume categories
        if 'monthly_volume' in df.columns:
            df['volume_category'] = pd.cut(
                df['monthly_volume'],
                bins=[0, 50000, 200000, 500000, float('inf')],
                labels=['small', 'medium', 'large', 'enterprise']
            )
        
        return df
    
    def detect_fraud_patterns(self, transactions_df: pd.DataFrame) -> List[FraudAlert]:
        """Detect potential fraud patterns in transactions"""
        logger.info("Detecting fraud patterns")
        
        alerts = []
        
        # Pattern 1: Unusually large transactions
        large_transactions = transactions_df[transactions_df['amount'] > transactions_df['amount'].quantile(0.95)]
        for _, transaction in large_transactions.iterrows():
            alert = FraudAlert(
                alert_id=f"ALERT_{len(alerts):06d}",
                transaction_id=transaction['transaction_id'],
                customer_id=transaction['customer_id'],
                risk_score=0.7,
                alert_type="large_transaction",
                description=f"Transaction amount ${transaction['amount']} exceeds 95th percentile"
            )
            alerts.append(alert)
        
        # Pattern 2: Multiple transactions in short time
        customer_transactions = transactions_df.groupby('customer_id').agg({
            'transaction_date': ['count', 'min', 'max'],
            'amount': 'sum'
        }).reset_index()
        
        customer_transactions.columns = ['customer_id', 'transaction_count', 'first_transaction', 'last_transaction', 'total_amount']
        customer_transactions['time_span_hours'] = (
            customer_transactions['last_transaction'] - customer_transactions['first_transaction']
        ).dt.total_seconds() / 3600
        
        suspicious_customers = customer_transactions[
            (customer_transactions['transaction_count'] >= 10) & 
            (customer_transactions['time_span_hours'] <= 24)
        ]
        
        for _, customer in suspicious_customers.iterrows():
            alert = FraudAlert(
                alert_id=f"ALERT_{len(alerts):06d}",
                transaction_id="MULTIPLE",
                customer_id=customer['customer_id'],
                risk_score=0.8,
                alert_type="rapid_transactions",
                description=f"Customer made {customer['transaction_count']} transactions in {customer['time_span_hours']:.1f} hours"
            )
            alerts.append(alert)
        
        # Pattern 3: Night transactions (higher risk)
        night_transactions = transactions_df[transactions_df['is_night'] == True]
        for _, transaction in night_transactions.iterrows():
            if transaction['amount'] > 100:  # Only flag significant night transactions
                alert = FraudAlert(
                    alert_id=f"ALERT_{len(alerts):06d}",
                    transaction_id=transaction['transaction_id'],
                    customer_id=transaction['customer_id'],
                    risk_score=0.6,
                    alert_type="night_transaction",
                    description=f"Large night transaction: ${transaction['amount']} at {transaction['hour']}:00"
                )
                alerts.append(alert)
        
        logger.info(f"Generated {len(alerts)} fraud alerts")
        return alerts
    
    def load_data(self, df: pd.DataFrame, table_name: str) -> bool:
        """Load processed data to storage"""
        logger.info(f"Loading processed data for {table_name}")
        
        try:
            # Save to processed directory
            output_path = f"{PROCESSED_DATA_DIR}/{table_name}_processed.csv"
            df.to_csv(output_path, index=False)
            
            # Also save as JSON for API consumption
            json_path = f"{PROCESSED_DATA_DIR}/{table_name}_processed.json"
            df.to_json(json_path, orient='records', date_format='iso')
            
            logger.info(f"Successfully loaded {len(df)} records to {output_path}")
            return True
            
        except Exception as e:
            logger.error(f"Error loading data for {table_name}: {str(e)}")
            return False
    
    def run_pipeline(self, data_files: Dict[str, str]) -> Dict[str, any]:
        """Run the complete data pipeline"""
        logger.info("Starting data pipeline execution")
        
        results = {
            'quality_reports': [],
            'fraud_alerts': [],
            'processed_tables': {},
            'errors': []
        }
        
        try:
            # Process each data file
            for table_name, file_path in data_files.items():
                logger.info(f"Processing {table_name} from {file_path}")
                
                # Extract
                df = self.extract_data(file_path)
                
                # Validate
                quality_report = self.validate_data_quality(df, table_name)
                results['quality_reports'].append(quality_report)
                
                # Transform
                transformed_df = self.transform_data(df, table_name)
                
                # Load
                success = self.load_data(transformed_df, table_name)
                if success:
                    results['processed_tables'][table_name] = len(transformed_df)
                
                # Special processing for transactions
                if table_name == "transactions":
                    fraud_alerts = self.detect_fraud_patterns(transformed_df)
                    results['fraud_alerts'] = fraud_alerts
                    
                    # Save fraud alerts
                    if fraud_alerts:
                        alerts_df = pd.DataFrame([alert.dict() for alert in fraud_alerts])
                        alerts_df.to_csv(f"{PROCESSED_DATA_DIR}/fraud_alerts.csv", index=False)
        
        except Exception as e:
            error_msg = f"Pipeline error: {str(e)}"
            logger.error(error_msg)
            results['errors'].append(error_msg)
        
        logger.info("Data pipeline execution completed")
        return results

def main():
    """Run the data pipeline with sample data"""
    pipeline = FinancialDataPipeline()
    
    # Define data files to process
    data_files = {
        'customers': f"{RAW_DATA_DIR}/customers.csv",
        'merchants': f"{RAW_DATA_DIR}/merchants.csv",
        'transactions': f"{RAW_DATA_DIR}/transactions.csv"
    }
    
    # Run pipeline
    results = pipeline.run_pipeline(data_files)
    
    # Print summary
    print("\n=== Pipeline Execution Summary ===")
    print(f"Processed tables: {results['processed_tables']}")
    print(f"Quality reports generated: {len(results['quality_reports'])}")
    print(f"Fraud alerts generated: {len(results['fraud_alerts'])}")
    print(f"Errors: {len(results['errors'])}")
    
    if results['errors']:
        print("\nErrors:")
        for error in results['errors']:
            print(f"  - {error}")

if __name__ == "__main__":
    main()
