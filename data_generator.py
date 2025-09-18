"""
Data generator for creating realistic financial transaction data
"""
import random
import json
from datetime import datetime, timedelta
from faker import Faker
from typing import List, Dict
import pandas as pd
from data_models import Transaction, Customer, Merchant, TransactionStatus, MerchantCategory

fake = Faker()

class FinancialDataGenerator:
    """Generate realistic financial transaction data for testing and development"""
    
    def __init__(self):
        self.customers = []
        self.merchants = []
        self.transactions = []
        
    def generate_customers(self, count: int = 1000) -> List[Customer]:
        """Generate customer data"""
        customers = []
        for i in range(count):
            customer = Customer(
                customer_id=f"CUST_{i:06d}",
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                email=fake.email(),
                phone=fake.phone_number(),
                registration_date=fake.date_time_between(start_date='-2y', end_date='now'),
                credit_score=random.randint(300, 850),
                annual_income=random.uniform(25000, 200000),
                risk_level=random.choice(['low', 'medium', 'high'])
            )
            customers.append(customer)
        
        self.customers = customers
        return customers
    
    def generate_merchants(self, count: int = 500) -> List[Merchant]:
        """Generate merchant data"""
        merchants = []
        for i in range(count):
            merchant = Merchant(
                merchant_id=f"MERCH_{i:06d}",
                merchant_name=fake.company(),
                category=random.choice(list(MerchantCategory)),
                location=f"{fake.city()}, {fake.state()}",
                registration_date=fake.date_time_between(start_date='-3y', end_date='-1y'),
                monthly_volume=random.uniform(10000, 1000000),
                risk_score=random.uniform(0.1, 0.9)
            )
            merchants.append(merchant)
        
        self.merchants = merchants
        return merchants
    
    def generate_transactions(self, count: int = 10000) -> List[Transaction]:
        """Generate transaction data"""
        if not self.customers or not self.merchants:
            raise ValueError("Generate customers and merchants first")
        
        transactions = []
        currencies = ['USD', 'EUR', 'GBP', 'JPY', 'CAD', 'AUD']
        
        for i in range(count):
            # Create some fraudulent patterns
            is_fraudulent = random.random() < 0.05  # 5% fraud rate
            
            customer = random.choice(self.customers)
            merchant = random.choice(self.merchants)
            
            # Generate amount based on merchant category and fraud patterns
            base_amount = self._get_base_amount(merchant.category)
            if is_fraudulent:
                amount = base_amount * random.uniform(5, 20)  # Fraudulent transactions are larger
            else:
                amount = base_amount * random.uniform(0.5, 3.0)
            
            # Generate transaction date (more recent transactions)
            transaction_date = fake.date_time_between(start_date='-30d', end_date='now')
            
            transaction = Transaction(
                transaction_id=f"TXN_{i:08d}",
                customer_id=customer.customer_id,
                merchant_id=merchant.merchant_id,
                amount=round(amount, 2),
                currency=random.choice(currencies),
                merchant_category=merchant.category,
                transaction_date=transaction_date,
                status=random.choice(list(TransactionStatus)),
                location=f"{fake.city()}, {fake.state()}" if random.random() < 0.8 else None,
                device_id=f"DEV_{random.randint(1000, 9999)}" if random.random() < 0.7 else None
            )
            transactions.append(transaction)
        
        self.transactions = transactions
        return transactions
    
    def _get_base_amount(self, category: MerchantCategory) -> float:
        """Get base transaction amount by merchant category"""
        category_amounts = {
            MerchantCategory.GROCERY: random.uniform(20, 200),
            MerchantCategory.GAS_STATION: random.uniform(30, 100),
            MerchantCategory.RESTAURANT: random.uniform(15, 150),
            MerchantCategory.RETAIL: random.uniform(25, 500),
            MerchantCategory.ONLINE: random.uniform(10, 300),
            MerchantCategory.PHARMACY: random.uniform(15, 100),
            MerchantCategory.ENTERTAINMENT: random.uniform(20, 200),
            MerchantCategory.TRAVEL: random.uniform(100, 2000),
            MerchantCategory.UTILITIES: random.uniform(50, 300),
            MerchantCategory.OTHER: random.uniform(10, 250)
        }
        return category_amounts.get(category, 50)
    
    def save_to_csv(self, output_dir: str = "data/raw"):
        """Save generated data to CSV files"""
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        if self.customers:
            customers_df = pd.DataFrame([c.dict() for c in self.customers])
            customers_df.to_csv(f"{output_dir}/customers.csv", index=False)
        
        if self.merchants:
            merchants_df = pd.DataFrame([m.dict() for m in self.merchants])
            merchants_df.to_csv(f"{output_dir}/merchants.csv", index=False)
        
        if self.transactions:
            transactions_df = pd.DataFrame([t.dict() for t in self.transactions])
            transactions_df.to_csv(f"{output_dir}/transactions.csv", index=False)
    
    def save_to_json(self, output_dir: str = "data/raw"):
        """Save generated data to JSON files"""
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        if self.customers:
            with open(f"{output_dir}/customers.json", 'w') as f:
                json.dump([c.dict() for c in self.customers], f, indent=2, default=str)
        
        if self.merchants:
            with open(f"{output_dir}/merchants.json", 'w') as f:
                json.dump([m.dict() for m in self.merchants], f, indent=2, default=str)
        
        if self.transactions:
            with open(f"{output_dir}/transactions.json", 'w') as f:
                json.dump([t.dict() for t in self.transactions], f, indent=2, default=str)

def main():
    """Generate sample data for the project"""
    generator = FinancialDataGenerator()
    
    print("Generating customers...")
    customers = generator.generate_customers(1000)
    print(f"Generated {len(customers)} customers")
    
    print("Generating merchants...")
    merchants = generator.generate_merchants(500)
    print(f"Generated {len(merchants)} merchants")
    
    print("Generating transactions...")
    transactions = generator.generate_transactions(10000)
    print(f"Generated {len(transactions)} transactions")
    
    print("Saving data to files...")
    generator.save_to_csv()
    generator.save_to_json()
    
    print("Data generation complete!")

if __name__ == "__main__":
    main()
