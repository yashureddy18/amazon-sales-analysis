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
amazon-sales-analysis/
├── Amazon Sale Report.csv          # Raw sales data
├── amazon_sales_analysis.py        # Core analysis engine
├── visualization_dashboard.py      # Visualization generator
├── interactive_dashboard.py        # Interactive dashboard
├── insights_report.py             # Insights and recommendations generator
├── requirements.txt                # Python dependencies
└── README.md                      # Project documentation
```

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Installation Steps

1. **Install required dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Verify installation**
   ```bash
   python amazon_sales_analysis.py
   ```

## 📖 Usage Guide

### 1. Basic Analysis
Run the core analysis script to get comprehensive statistics:
```bash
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

## 📊 Key Metrics Tracked

### Financial Metrics
- Total Revenue
- Average Order Value
- Revenue Growth Rate
- Customer Lifetime Value
- High-Value Customer Contribution

### Operational Metrics
- Order Cancellation Rate
- Successful Delivery Rate
- Fulfillment Efficiency
- Courier Performance
- Processing Time

### Customer Metrics
- B2B vs B2C Revenue Split
- Geographic Distribution
- Purchase Frequency
- Peak Ordering Patterns
- Customer Segmentation

### Product Metrics
- Category Performance
- Size Preferences
- Price Sensitivity
- Product Mix Analysis
- Inventory Turnover

## 📈 Output Files

The project generates several output files in the `../deliverables/` folder:

### Visualizations
- `category_performance.png` - Category-wise performance charts
- `geographical_analysis.png` - Regional sales analysis
- `temporal_analysis.png` - Time-based trend analysis
- `product_analysis.png` - Product-specific metrics
- `correlation_heatmap.png` - Variable correlation matrix

### Reports
- `AMAZON_SALES_ANALYSIS_REPORT.md` - Comprehensive insights report

## 🔧 Customization

### Adding New Analysis
1. Create new analysis methods in the `AmazonSalesAnalyzer` class
2. Add visualization methods in `SalesVisualizer` class
3. Update the interactive dashboard menu in `InteractiveDashboard` class

### Modifying Visualizations
- Edit color schemes in `plt.style.use()` settings
- Modify chart types and layouts in visualization methods
- Add new chart types using matplotlib/seaborn

### Custom Reports
- Modify report templates in `InsightsReportGenerator` class
- Add new recommendation logic in `_strategic_recommendations()` method
- Customize KPI calculations in analysis methods

## 📋 Data Requirements

### Expected Columns
The analysis expects the following columns in the CSV file:
- `Order ID` - Unique order identifier
- `Date` - Order date (MM-DD-YY format)
- `Status` - Order status (Shipped, Cancelled, etc.)
- `Fulfilment` - Fulfillment method
- `Sales Channel` - Sales channel information
- `Category` - Product category
- `Size` - Product size
- `Qty` - Quantity ordered
- `Amount` - Order amount in INR
- `ship-city` - Shipping city
- `ship-state` - Shipping state
- `B2B` - Business to business flag

### Data Quality
- Ensure consistent date formats
- Handle missing values appropriately
- Validate numeric columns
- Check for duplicate records

## 🚨 Troubleshooting

### Common Issues

1. **Import Errors**
   ```bash
   pip install --upgrade pandas numpy matplotlib seaborn
   ```

2. **File Not Found**
   - Ensure `Amazon Sale Report.csv` is in the project directory
   - Check file path and permissions

3. **Memory Issues**
   - For large datasets, consider processing in chunks
   - Close unnecessary applications to free memory

4. **Visualization Display Issues**
   - Ensure matplotlib backend is properly configured
   - Try using `plt.show()` or saving to file instead

### Performance Optimization
- Use data sampling for very large datasets
- Optimize pandas operations with vectorization
- Consider using Dask for out-of-core computation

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

## 📄 License

This project is open-source and available under the MIT License.

## 📞 Support

For questions, issues, or suggestions:
- Create an issue in the project repository
- Review the documentation and troubleshooting guide
- Check for existing solutions before posting new issues

## 🔄 Version History

### Version 1.0.0
- Initial release with core analysis features
- Interactive dashboard implementation
- Comprehensive visualization suite
- Automated insights and recommendations
- Full documentation and setup guide

---

**Note:** This project is designed to work with Amazon sales data but can be adapted for other e-commerce datasets with minor modifications to column mappings and analysis logic.
