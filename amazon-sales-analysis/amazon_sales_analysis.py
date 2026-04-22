import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class AmazonSalesAnalyzer:
    def __init__(self, file_path):
        """Initialize the analyzer with the dataset"""
        self.df = pd.read_csv(file_path)
        self.clean_data()
        
    def clean_data(self):
        """Clean and preprocess the data"""
        print("Data Cleaning Started...")
        
        # Convert date column to datetime
        self.df['Date'] = pd.to_datetime(self.df['Date'], format='mixed')
        
        # Clean amount column - remove any non-numeric characters and convert to float
        self.df['Amount'] = pd.to_numeric(self.df['Amount'], errors='coerce')
        
        # Fill missing values
        self.df['Amount'].fillna(0, inplace=True)
        self.df['Qty'].fillna(0, inplace=True)
        
        # Extract month and year for analysis
        self.df['Month'] = self.df['Date'].dt.month_name()
        self.df['Year'] = self.df['Date'].dt.year
        
        print(f"Dataset loaded: {len(self.df)} records")
        print(f"Date range: {self.df['Date'].min()} to {self.df['Date'].max()}")
        
    def basic_statistics(self):
        """Display basic statistics about the dataset"""
        print("\n=== BASIC STATISTICS ===")
        print(f"Total Orders: {len(self.df):,}")
        print(f"Total Revenue: ₹{self.df['Amount'].sum():,.2f}")
        print(f"Total Quantity Sold: {self.df['Qty'].sum():,}")
        print(f"Average Order Value: ₹{self.df['Amount'].mean():.2f}")
        print(f"Unique Products: {self.df['Category'].nunique()}")
        print(f"Unique States: {self.df['ship-state'].nunique()}")
        
        # Order status breakdown
        print("\n=== ORDER STATUS BREAKDOWN ===")
        status_counts = self.df['Status'].value_counts()
        for status, count in status_counts.items():
            percentage = (count / len(self.df)) * 100
            print(f"{status}: {count:,} ({percentage:.1f}%)")
    
    def category_analysis(self):
        """Analyze sales by product category"""
        print("\n=== CATEGORY ANALYSIS ===")
        
        category_stats = self.df.groupby('Category').agg({
            'Amount': ['sum', 'mean', 'count'],
            'Qty': 'sum'
        }).round(2)
        
        category_stats.columns = ['Total Revenue', 'Avg Order Value', 'Order Count', 'Total Quantity']
        category_stats = category_stats.sort_values('Total Revenue', ascending=False)
        
        print(category_stats)
        return category_stats
    
    def geographical_analysis(self):
        """Analyze sales by geography"""
        print("\n=== GEOGRAPHICAL ANALYSIS ===")
        
        # State-wise analysis
        state_stats = self.df.groupby('ship-state').agg({
            'Amount': ['sum', 'count'],
            'Qty': 'sum'
        }).round(2)
        
        state_stats.columns = ['Total Revenue', 'Order Count', 'Total Quantity']
        state_stats = state_stats.sort_values('Total Revenue', ascending=False).head(10)
        
        print("Top 10 States by Revenue:")
        print(state_stats)
        return state_stats
    
    def temporal_analysis(self):
        """Analyze sales trends over time"""
        print("\n=== TEMPORAL ANALYSIS ===")
        
        # Monthly trends
        monthly_stats = self.df.groupby(['Year', 'Month']).agg({
            'Amount': 'sum',
            'Qty': 'sum',
            'Order ID': 'count'
        }).round(2)
        
        monthly_stats.columns = ['Total Revenue', 'Total Quantity', 'Order Count']
        monthly_stats = monthly_stats.sort_values(['Year', 'Month'])
        
        print("Monthly Sales Trends:")
        print(monthly_stats.tail(12))  # Show last 12 months
        return monthly_stats
    
    def fulfillment_analysis(self):
        """Analyze fulfillment methods"""
        print("\n=== FULFILLMENT ANALYSIS ===")
        
        fulfillment_stats = self.df.groupby('Fulfilment').agg({
            'Amount': ['sum', 'mean', 'count'],
            'Qty': 'sum'
        }).round(2)
        
        fulfillment_stats.columns = ['Total Revenue', 'Avg Order Value', 'Order Count', 'Total Quantity']
        print(fulfillment_stats)
        return fulfillment_stats
    
    def size_analysis(self):
        """Analyze product size preferences"""
        print("\n=== SIZE ANALYSIS ===")
        
        size_stats = self.df.groupby('Size').agg({
            'Amount': ['sum', 'count'],
            'Qty': 'sum'
        }).round(2)
        
        size_stats.columns = ['Total Revenue', 'Order Count', 'Total Quantity']
        size_stats = size_stats.sort_values('Total Revenue', ascending=False)
        
        print(size_stats)
        return size_stats
    
    def generate_insights(self):
        """Generate key insights from the analysis"""
        print("\n=== KEY INSIGHTS ===")
        
        # Best performing category
        best_category = self.df.groupby('Category')['Amount'].sum().idxmax()
        best_category_revenue = self.df.groupby('Category')['Amount'].sum().max()
        
        # Best performing state
        best_state = self.df.groupby('ship-state')['Amount'].sum().idxmax()
        best_state_revenue = self.df.groupby('ship-state')['Amount'].sum().max()
        
        # Most popular size
        popular_size = self.df.groupby('Size')['Qty'].sum().idxmax()
        
        # Cancellation rate
        cancellation_rate = (self.df['Status'] == 'Cancelled').mean() * 100
        
        # B2B vs B2C
        b2b_orders = self.df[self.df['B2B'] == True]['Amount'].sum()
        b2c_orders = self.df[self.df['B2B'] == False]['Amount'].sum()
        
        print(f"🏆 Best Category: {best_category} (₹{best_category_revenue:,.2f})")
        print(f"📍 Best State: {best_state} (₹{best_state_revenue:,.2f})")
        print(f"📏 Most Popular Size: {popular_size}")
        print(f"❌ Cancellation Rate: {cancellation_rate:.1f}%")
        print(f"🏢 B2B Revenue: ₹{b2b_orders:,.2f}")
        print(f"🛒 B2C Revenue: ₹{b2c_orders:,.2f}")
        
        return {
            'best_category': best_category,
            'best_state': best_state,
            'popular_size': popular_size,
            'cancellation_rate': cancellation_rate,
            'b2b_revenue': b2b_orders,
            'b2c_revenue': b2c_orders
        }

def main():
    """Main function to run the analysis"""
    print("🚀 Amazon Sales Data Analysis Started")
    print("=" * 50)
    
    # Initialize analyzer
    analyzer = AmazonSalesAnalyzer('Amazon Sale Report.csv')
    
    # Run all analyses
    analyzer.basic_statistics()
    category_stats = analyzer.category_analysis()
    state_stats = analyzer.geographical_analysis()
    monthly_stats = analyzer.temporal_analysis()
    fulfillment_stats = analyzer.fulfillment_analysis()
    size_stats = analyzer.size_analysis()
    insights = analyzer.generate_insights()
    
    print("\n✅ Analysis Complete!")
    print("=" * 50)
    
    return analyzer, insights

if __name__ == "__main__":
    analyzer, insights = main()
