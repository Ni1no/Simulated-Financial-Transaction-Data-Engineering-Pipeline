"""
Main script to run the complete financial data engineering project
"""
import os
import sys
import time
import subprocess
from pathlib import Path

def print_banner():
    """Print project banner"""
    banner = """
    ================================================================
    
           Financial Data Engineering Project
    
       A comprehensive data pipeline for financial transactions
    
    ================================================================
    """
    print(banner)

def check_dependencies():
    """Check if required dependencies are installed"""
    print("Checking dependencies...")
    
    try:
        import pandas
        import numpy
        import fastapi
        import dash
        import plotly
        import pydantic
        import loguru
        import faker
        print("All dependencies are installed")
        return True
    except ImportError as e:
        print(f"Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def create_directories():
    """Create necessary directories"""
    print("Creating project directories...")
    
    directories = [
        "data/raw",
        "data/processed", 
        "logs"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"  Created: {directory}")
    
    print("Directories created successfully")

def generate_sample_data():
    """Generate sample data"""
    print("Generating sample data...")
    
    try:
        from data_generator import main as generate_data
        generate_data()
        print("Sample data generated successfully")
        return True
    except Exception as e:
        print(f"Error generating data: {e}")
        return False

def run_data_pipeline():
    """Run the data processing pipeline"""
    print("Running data pipeline...")
    
    try:
        from data_pipeline import main as run_pipeline
        run_pipeline()
        print("Data pipeline completed successfully")
        return True
    except Exception as e:
        print(f"Error in data pipeline: {e}")
        return False

def start_api():
    """Start the REST API"""
    print("Starting REST API...")
    print("  API will be available at: http://localhost:8000")
    print("  API documentation: http://localhost:8000/docs")
    
    try:
        import uvicorn
        from api import app
        uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
    except Exception as e:
        print(f"Error starting API: {e}")

def start_dashboard():
    """Start the dashboard"""
    print("Starting dashboard...")
    print("  Dashboard will be available at: http://localhost:8050")
    
    try:
        from dashboard import main as run_dashboard
        run_dashboard()
    except Exception as e:
        print(f"Error starting dashboard: {e}")

def show_project_summary():
    """Show project summary and next steps"""
    summary = """
    Project Setup Complete!
    
    What was created:
    - Sample financial data (customers, merchants, transactions)
    - ETL data pipeline with fraud detection
    - REST API for data access
    - Interactive dashboard for visualization
    - Comprehensive documentation
    
    Next Steps:
    1. Start the API: python api.py
    2. Start the dashboard: python dashboard.py
    3. Explore the data through the web interfaces
    4. Review the generated fraud alerts
    5. Check data quality reports in logs/
    
    Key Files:
    - data_generator.py - Creates sample data
    - data_pipeline.py - Main ETL pipeline
    - api.py - REST API server
    - dashboard.py - Interactive dashboard
    - README.md - Complete documentation
    
    Perfect for Financial Data Internships!
    This project demonstrates real-world data engineering skills
    including ETL pipelines, fraud detection, data quality, and APIs.
    """
    print(summary)

def main():
    """Main project runner"""
    print_banner()
    
    # Check if user wants to run everything or specific components
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "api":
            start_api()
        elif command == "dashboard":
            start_dashboard()
        elif command == "pipeline":
            if check_dependencies():
                create_directories()
                if generate_sample_data():
                    run_data_pipeline()
        elif command == "generate":
            if check_dependencies():
                create_directories()
                generate_sample_data()
        else:
            print(f"Unknown command: {command}")
            print("Available commands: api, dashboard, pipeline, generate")
    else:
        # Run full setup
        print("Starting full project setup...")
        
        if not check_dependencies():
            return
        
        create_directories()
        
        if not generate_sample_data():
            return
        
        if not run_data_pipeline():
            return
        
        show_project_summary()
        
        # Ask user what they want to start
        print("\nWhat would you like to start?")
        print("1. REST API (port 8000)")
        print("2. Dashboard (port 8050)")
        print("3. Both (in separate terminals)")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            start_api()
        elif choice == "2":
            start_dashboard()
        elif choice == "3":
            print("\nStarting both services...")
            print("You'll need to run these in separate terminals:")
            print("Terminal 1: python run_project.py api")
            print("Terminal 2: python run_project.py dashboard")
        elif choice == "4":
            print("Goodbye!")
        else:
            print("Invalid choice. Exiting.")

if __name__ == "__main__":
    main()
