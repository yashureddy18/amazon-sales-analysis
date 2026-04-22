# Amazon Sales Data Analysis Project

A comprehensive data analysis project for Amazon sales data that provides insights, visualizations, and strategic recommendations for business optimization.

## 📊 Project Overview

This project analyzes Amazon sales data to uncover trends, patterns, and actionable insights that can help optimize sales performance, customer satisfaction, and operational efficiency.

## 🚀 Features

### Core Analysis Components
- **Data Cleaning & Preprocessing**: Automated data cleaning and preparation
- **Statistical Analysis**: Comprehensive statistical summaries and metrics
- **Category Performance Analysis**: Product category performance insights
- **Geographical Analysis**: Regional and location-based sales patterns
- **Temporal Analysis**: Time-based trends and seasonal patterns
- **Product Analysis**: Size preferences and fulfillment analysis
- **Revenue Analysis**: Detailed revenue metrics and customer value analysis

### Visualization Dashboard
- **Interactive Charts**: Multiple visualization types for different analysis perspectives
- **Performance Metrics**: Real-time KPI tracking and visualization
- **Geographic Heatmaps**: Regional performance visualization
- **Trend Analysis**: Time-series charts for trend identification

### Strategic Insights
- **Automated Recommendations**: AI-powered strategic recommendations
- **Performance Scoring**: Operational efficiency metrics
- **Market Analysis**: Competitive positioning insights
- **Growth Opportunities**: Identified areas for business expansion

## 📁 Project Structure

```
innobyte/
├── amazon-sales-analysis/          # Main project folder
│   ├── Amazon Sale Report.csv     # Raw sales data
│   ├── amazon_sales_analysis.py   # Core analysis engine
│   ├── visualization_dashboard.py # Visualization generator
│   ├── interactive_dashboard.py   # Interactive dashboard
│   ├── insights_report.py        # Insights and recommendations generator
│   ├── requirements.txt          # Python dependencies
│   └── README.md                # Project documentation
├── deliverables/                 # Generated deliverables
│   ├── AMAZON_SALES_ANALYSIS_REPORT.md  # Comprehensive analysis report
│   ├── README.md                 # Project documentation
│   ├── category_performance.png   # Category analysis charts
│   ├── geographical_analysis.png  # Regional performance
│   ├── temporal_analysis.png      # Time-based trends
│   ├── product_analysis.png       # Product insights
│   └── correlation_heatmap.png   # Variable correlations
├── Amazon Sale Report.csv        # Original data file
└── README.md                     # This file - GitHub main README
```

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd innobyte
   ```

2. **Navigate to project folder**
   ```bash
   cd amazon-sales-analysis
   ```

3. **Install required dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify installation**
   ```bash
   python amazon_sales_analysis.py
   ```

## 📖 Usage Guide

### 1. Basic Analysis
Run the core analysis script to get comprehensive statistics:
```bash
cd amazon-sales-analysis
python amazon_sales_analysis.py
```

### 2. Generate Visualizations
Create detailed visualizations and charts:
```bash
python visualization_dashboard.py
```

### 3. Interactive Dashboard
Launch the interactive dashboard for exploratory analysis:
```bash
python interactive_dashboard.py
```

### 4. Generate Insights Report
Create a comprehensive insights report with recommendations:
```bash
python insights_report.py
```

## 🎯 Interactive Dashboard Features

The interactive dashboard provides 9 main analysis options:

1. **📈 Overview Statistics** - Key performance indicators and metrics
2. **🏷️ Category Analysis** - Product category performance with visualizations
3. **📍 Geographical Analysis** - State and city-wise sales analysis
4. **📅 Temporal Analysis** - Time-based trends and patterns
5. **📦 Product Analysis** - Size preferences and fulfillment analysis
6. **🚚 Fulfillment Analysis** - Operational efficiency metrics
7. **💰 Revenue Analysis** - Detailed revenue breakdown and insights
8. **🎯 Custom Analysis** - Analyze specific columns of your choice
9. **📋 Generate Full Report** - Create comprehensive performance report

## 📊 Key Metrics & Findings

### Financial Performance
- **Total Revenue:** ₹78,590,170.25
- **Total Orders:** 128,976
- **Average Order Value:** ₹609.34
- **Monthly Growth Rate:** 8524.6%

### Product Insights
- **Top Category:** T-shirts (₹39.2M revenue, 49.9% of total)
- **Most Popular Size:** M (22,373 orders)
- **Category Diversity:** 9 product categories analyzed

### Customer Behavior
- **B2B Revenue:** 0.8% vs **B2C Revenue:** 99.2%
- **Peak Ordering:** Sundays
- **Top Cities:** Bengaluru, Hyderabad, Mumbai

### Geographical Distribution
- **Top State:** Maharashtra (₹13.34M, 17% market share)
- **Market Concentration:** Top 3 states = 43.2% of revenue
- **Coverage:** 69 states across India

### Operational Metrics
- **Cancellation Rate:** 14.2% (requires attention)
- **Successful Delivery Rate:** 22.3%
- **Best Fulfillment:** Amazon fulfillment

## 📈 Deliverables

### Generated Analysis
- **Comprehensive Report:** `deliverables/AMAZON_SALES_ANALYSIS_REPORT.md`
- **Visualizations:** 5 high-resolution PNG charts
- **Strategic Recommendations:** 3 prioritized action items

### Visualizations Included
1. **Category Performance** - Revenue, orders, AOV by category
2. **Geographical Analysis** - State and city performance
3. **Temporal Analysis** - Time-based trends and patterns
4. **Product Analysis** - Size preferences and fulfillment
5. **Correlation Heatmap** - Variable relationships

## 🎯 Strategic Recommendations

### 🔴 High Priority
1. **Address Cancellation Rate** (14.2% vs industry <10%)
   - Investigate root causes
   - Improve inventory management
   - Enhance order processing

### 🟡 Medium Priority
2. **Develop B2B Growth Strategy** (Only 0.8% of revenue)
   - Target business customers
   - Create bulk ordering options
   - Develop B2B pricing models

3. **Geographic Market Expansion** (Top 3 states = 43.2%)
   - Enter underpenetrated markets
   - Regional marketing campaigns
   - Logistics optimization

## 🔧 Customization

### Adding New Analysis
1. Create new analysis methods in the `AmazonSalesAnalyzer` class
2. Add visualization methods in `SalesVisualizer` class
3. Update the interactive dashboard menu in `InteractiveDashboard` class

### Modifying Visualizations
- Edit color schemes in `plt.style.use()` settings
- Modify chart types and layouts in visualization methods
- Add new chart types using matplotlib/seaborn

## 📋 Data Requirements

### Expected Columns
- `Order ID` - Unique order identifier
- `Date` - Order date (MM-DD-YY format)
- `Status` - Order status
- `Fulfilment` - Fulfillment method
- `Sales Channel` - Sales channel information
- `Category` - Product category
- `Size` - Product size
- `Qty` - Quantity ordered
- `Amount` - Order amount in INR
- `ship-city` - Shipping city
- `ship-state` - Shipping state
- `B2B` - Business to business flag

## 🚨 Troubleshooting

### Common Issues

1. **Import Errors**
   ```bash
   pip install --upgrade pandas numpy matplotlib seaborn
   ```

2. **File Not Found**
   - Ensure `Amazon Sale Report.csv` is in the `amazon-sales-analysis/` directory
   - Check file path and permissions

3. **Memory Issues**
   - For large datasets, consider processing in chunks
   - Close unnecessary applications to free memory

## 🤝 Contributing

### Development Guidelines
1. Follow PEP 8 Python style guidelines
2. Add comprehensive docstrings
3. Include error handling
4. Test with sample data
5. Update documentation

### Adding Features
1. Fork the repository
2. Create feature branch
3. Implement changes
4. Add tests
5. Submit pull request

## 📊 Project Statistics

- **Data Analyzed:** 128,976 orders
- **Time Period:** March 31, 2022 - June 29, 2022
- **Product Categories:** 9
- **Geographic Coverage:** 69 states
- **Analysis Scope:** Complete sales dataset

## 📄 License

This project is open-source and available under the MIT License.

## 📞 Support

For questions, issues, or suggestions:
- Create an issue in the project repository
- Review the documentation and troubleshooting guide
- Check for existing solutions before posting new issues

---

**🚀 Ready to analyze your Amazon sales data!**  

*This comprehensive analysis toolkit provides everything you need to extract actionable insights from e-commerce sales data.*
