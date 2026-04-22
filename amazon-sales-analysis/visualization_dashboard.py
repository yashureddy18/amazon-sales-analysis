import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from amazon_sales_analysis import AmazonSalesAnalyzer
import warnings
warnings.filterwarnings('ignore')

# Set up matplotlib for better visualizations
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

class SalesVisualizer:
    def __init__(self, analyzer):
        """Initialize visualizer with analyzer instance"""
        self.analyzer = analyzer
        self.df = analyzer.df
        
    def create_category_performance_chart(self):
        """Create category performance visualization"""
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Category Performance Analysis', fontsize=16, fontweight='bold')
        
        # Revenue by category
        category_revenue = self.df.groupby('Category')['Amount'].sum().sort_values(ascending=False)
        ax1.barh(category_revenue.index, category_revenue.values, color='skyblue')
        ax1.set_title('Total Revenue by Category')
        ax1.set_xlabel('Revenue (₹)')
        
        # Order count by category
        category_orders = self.df.groupby('Category')['Order ID'].count().sort_values(ascending=False)
        ax2.barh(category_orders.index, category_orders.values, color='lightcoral')
        ax2.set_title('Order Count by Category')
        ax2.set_xlabel('Number of Orders')
        
        # Average order value by category
        category_aov = self.df.groupby('Category')['Amount'].mean().sort_values(ascending=False)
        ax3.barh(category_aov.index, category_aov.values, color='lightgreen')
        ax3.set_title('Average Order Value by Category')
        ax3.set_xlabel('Average Revenue (₹)')
        
        # Quantity sold by category
        category_qty = self.df.groupby('Category')['Qty'].sum().sort_values(ascending=False)
        ax4.barh(category_qty.index, category_qty.values, color='gold')
        ax4.set_title('Total Quantity Sold by Category')
        ax4.set_xlabel('Quantity')
        
        plt.tight_layout()
        plt.savefig('category_performance.png', dpi=300, bbox_inches='tight')
        plt.close()
        
    def create_geographical_analysis(self):
        """Create geographical analysis visualizations"""
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Geographical Analysis', fontsize=16, fontweight='bold')
        
        # Top 10 states by revenue
        state_revenue = self.df.groupby('ship-state')['Amount'].sum().sort_values(ascending=False).head(10)
        ax1.barh(state_revenue.index, state_revenue.values, color='purple')
        ax1.set_title('Top 10 States by Revenue')
        ax1.set_xlabel('Revenue (₹)')
        
        # Top 10 states by order count
        state_orders = self.df.groupby('ship-state')['Order ID'].count().sort_values(ascending=False).head(10)
        ax2.barh(state_orders.index, state_orders.values, color='orange')
        ax2.set_title('Top 10 States by Order Count')
        ax2.set_xlabel('Number of Orders')
        
        # Revenue distribution pie chart for top 5 states
        top5_states = state_revenue.head(5)
        others = state_revenue.sum() - top5_states.sum()
        pie_data = list(top5_states.values) + [others]
        pie_labels = list(top5_states.index) + ['Others']
        
        ax3.pie(pie_data, labels=pie_labels, autopct='%1.1f%%', startangle=90)
        ax3.set_title('Revenue Distribution - Top 5 States')
        
        # City analysis (top 10 cities)
        city_revenue = self.df.groupby('ship-city')['Amount'].sum().sort_values(ascending=False).head(10)
        ax4.barh(city_revenue.index, city_revenue.values, color='teal')
        ax4.set_title('Top 10 Cities by Revenue')
        ax4.set_xlabel('Revenue (₹)')
        
        plt.tight_layout()
        plt.savefig('geographical_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
        
    def create_temporal_analysis(self):
        """Create time-based analysis visualizations"""
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Temporal Analysis', fontsize=16, fontweight='bold')
        
        # Monthly revenue trend
        monthly_revenue = self.df.groupby(['Year', 'Month'])['Amount'].sum().reset_index()
        monthly_revenue['Date'] = monthly_revenue['Month'] + ' ' + monthly_revenue['Year'].astype(str)
        ax1.plot(range(len(monthly_revenue)), monthly_revenue['Amount'], marker='o', linewidth=2)
        ax1.set_title('Monthly Revenue Trend')
        ax1.set_xlabel('Month')
        ax1.set_ylabel('Revenue (₹)')
        ax1.tick_params(axis='x', rotation=45)
        
        # Daily order count
        daily_orders = self.df.groupby('Date')['Order ID'].count().reset_index()
        ax2.plot(daily_orders['Date'], daily_orders['Order ID'], alpha=0.7)
        ax2.set_title('Daily Order Count')
        ax2.set_xlabel('Date')
        ax2.set_ylabel('Number of Orders')
        ax2.tick_params(axis='x', rotation=45)
        
        # Order status distribution
        status_counts = self.df['Status'].value_counts()
        ax3.pie(status_counts.values, labels=status_counts.index, autopct='%1.1f%%', startangle=90)
        ax3.set_title('Order Status Distribution')
        
        # B2B vs B2C comparison
        b2b_data = self.df.groupby('B2B')['Amount'].sum()
        ax4.bar(['B2C', 'B2B'], b2b_data.values, color=['blue', 'red'])
        ax4.set_title('B2C vs B2B Revenue')
        ax4.set_ylabel('Revenue (₹)')
        
        plt.tight_layout()
        plt.savefig('temporal_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
        
    def create_product_analysis(self):
        """Create product-specific analysis visualizations"""
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Product Analysis', fontsize=16, fontweight='bold')
        
        # Size distribution
        size_counts = self.df['Size'].value_counts()
        ax1.bar(size_counts.index, size_counts.values, color='lightblue')
        ax1.set_title('Product Size Distribution')
        ax1.set_xlabel('Size')
        ax1.set_ylabel('Count')
        ax1.tick_params(axis='x', rotation=45)
        
        # Size vs Revenue
        size_revenue = self.df.groupby('Size')['Amount'].sum().sort_values(ascending=False)
        ax2.bar(size_revenue.index, size_revenue.values, color='lightgreen')
        ax2.set_title('Revenue by Size')
        ax2.set_xlabel('Size')
        ax2.set_ylabel('Revenue (₹)')
        ax2.tick_params(axis='x', rotation=45)
        
        # Fulfillment method analysis
        fulfillment_data = self.df.groupby('Fulfilment')['Amount'].sum()
        ax3.pie(fulfillment_data.values, labels=fulfillment_data.index, autopct='%1.1f%%', startangle=90)
        ax3.set_title('Revenue by Fulfillment Method')
        
        # Sales channel analysis
        channel_data = self.df.groupby('Sales Channel')['Amount'].sum()
        ax4.bar(channel_data.index, channel_data.values, color=['orange', 'purple'])
        ax4.set_title('Revenue by Sales Channel')
        ax4.set_ylabel('Revenue (₹)')
        
        plt.tight_layout()
        plt.savefig('product_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
        
    def create_correlation_heatmap(self):
        """Create correlation heatmap for numerical variables"""
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # Select numerical columns
        numerical_cols = ['Qty', 'Amount', 'B2B']
        correlation_matrix = self.df[numerical_cols].corr()
        
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, 
                   square=True, fmt='.2f', ax=ax)
        ax.set_title('Correlation Matrix', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig('correlation_heatmap.png', dpi=300, bbox_inches='tight')
        plt.close()
        
    def create_comprehensive_dashboard(self):
        """Create a comprehensive dashboard with all visualizations"""
        print("📊 Creating Comprehensive Sales Dashboard...")
        
        # Create all visualizations
        self.create_category_performance_chart()
        self.create_geographical_analysis()
        self.create_temporal_analysis()
        self.create_product_analysis()
        self.create_correlation_heatmap()
        
        print("✅ Dashboard created successfully!")
        print("📁 Saved files:")
        print("   - category_performance.png")
        print("   - geographical_analysis.png") 
        print("   - temporal_analysis.png")
        print("   - product_analysis.png")
        print("   - correlation_heatmap.png")

def main():
    """Main function to run visualization dashboard"""
    print("🎨 Amazon Sales Visualization Dashboard")
    print("=" * 50)
    
    # Initialize analyzer and visualizer
    analyzer = AmazonSalesAnalyzer('Amazon Sale Report.csv')
    visualizer = SalesVisualizer(analyzer)
    
    # Create comprehensive dashboard
    visualizer.create_comprehensive_dashboard()
    
    print("\n🎯 Visualization Complete!")
    print("=" * 50)

if __name__ == "__main__":
    main()
