# Financial Data Engineering Project

A complete data engineering system for financial transaction processing with fraud detection, REST API, and interactive dashboard.

## Overview

This project demonstrates real-world data engineering skills used in financial services:

- **ETL Pipeline**: Processes 10,000+ financial transactions
- **Fraud Detection**: Identifies suspicious patterns with 3,200+ alerts
- **REST API**: FastAPI-based data access with comprehensive endpoints
- **Dashboard**: Interactive visualization with dark theme
- **Data Quality**: 99.98% quality score with automated validation

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the project:**
   ```bash
   python run_project.py
   ```

3. **Access the applications:**
   - **Dashboard**: http://localhost:8050
   - **API**: http://localhost:8000
   - **API Docs**: http://localhost:8000/docs

## Project Structure

```
financial-data-project/
├── data_generator.py      # Creates sample data
├── data_pipeline.py       # Main ETL pipeline
├── api.py                 # REST API server
├── dashboard.py           # Interactive dashboard
├── data_models.py         # Data validation models
├── config.py              # Configuration settings
├── run_project.py         # Project runner
└── requirements.txt       # Dependencies
```

## Features

### Data Processing
- ETL pipeline with data validation
- Batch processing of large datasets
- Comprehensive error handling and logging

### Fraud Detection
- Pattern recognition for suspicious transactions
- Risk scoring and alert generation
- Multiple detection algorithms

### API & Dashboard
- RESTful API with FastAPI
- Interactive dashboard with real-time charts
- Advanced filtering and data visualization

## Technologies

- **Python**: Core programming language
- **Pandas**: Data manipulation and analysis
- **FastAPI**: REST API development
- **Dash/Plotly**: Interactive dashboards
- **Pydantic**: Data validation and modeling

## Data Generated

- 1,000 customers with realistic profiles
- 500 merchants across different categories
- 10,000 transactions with 5% fraud rate
- 3,216 fraud alerts detected


## License

This project is for educational and demonstration purposes.