import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from amazon_sales_analysis import AmazonSalesAnalyzer
import warnings
warnings.filterwarnings('ignore')

# Set up matplotlib
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class InteractiveDashboard:
    def __init__(self, analyzer):
        """Initialize interactive dashboard"""
        self.analyzer = analyzer
        self.df = analyzer.df
        
    def display_menu(self):
        """Display interactive menu"""
        print("\n" + "="*60)
        print("📊 AMAZON SALES INTERACTIVE DASHBOARD")
        print("="*60)
        print("1. 📈 Overview Statistics")
        print("2. 🏷️  Category Analysis")
        print("3. 📍 Geographical Analysis")
        print("4. 📅 Temporal Analysis")
        print("5. 📦 Product Analysis")
        print("6. 🚚 Fulfillment Analysis")
        print("7. 💰 Revenue Analysis")
        print("8. 🎯 Custom Analysis")
        print("9. 📋 Generate Full Report")
        print("0. ❌ Exit")
        print("="*60)
        
    def overview_statistics(self):
        """Display overview statistics"""
        print("\n📈 OVERVIEW STATISTICS")
        print("-"*40)
        
        total_revenue = self.df['Amount'].sum()
        total_orders = len(self.df)
        total_quantity = self.df['Qty'].sum()
        avg_order_value = self.df['Amount'].mean()
        
        print(f"💰 Total Revenue: ₹{total_revenue:,.2f}")
        print(f"📦 Total Orders: {total_orders:,}")
        print(f"📊 Total Quantity: {total_quantity:,}")
        print(f"💳 Average Order Value: ₹{avg_order_value:.2f}")
        print(f"📅 Date Range: {self.df['Date'].min().strftime('%Y-%m-%d')} to {self.df['Date'].max().strftime('%Y-%m-%d')}")
        
        # Top metrics
        print(f"\n🏆 TOP PERFORMERS:")
        print(f"   Best Category: {self.df.groupby('Category')['Amount'].sum().idxmax()}")
        print(f"   Best State: {self.df.groupby('ship-state')['Amount'].sum().idxmax()}")
        print(f"   Best City: {self.df.groupby('ship-city')['Amount'].sum().idxmax()}")
        print(f"   Most Popular Size: {self.df.groupby('Size')['Qty'].sum().idxmax()}")
        
    def category_analysis(self):
        """Detailed category analysis"""
        print("\n🏷️ CATEGORY ANALYSIS")
        print("-"*40)
        
        category_stats = self.df.groupby('Category').agg({
            'Amount': ['sum', 'mean', 'count'],
            'Qty': 'sum'
        }).round(2)
        
        category_stats.columns = ['Total Revenue', 'Avg Order Value', 'Order Count', 'Total Quantity']
        category_stats = category_stats.sort_values('Total Revenue', ascending=False)
        
        print(category_stats)
        
        # Category performance chart
        plt.figure(figsize=(12, 8))
        category_revenue = self.df.groupby('Category')['Amount'].sum().sort_values(ascending=False)
        
        plt.subplot(2, 2, 1)
        category_revenue.plot(kind='bar', color='skyblue')
        plt.title('Revenue by Category')
        plt.xticks(rotation=45)
        
        plt.subplot(2, 2, 2)
        category_orders = self.df.groupby('Category')['Order ID'].count().sort_values(ascending=False)
        category_orders.plot(kind='bar', color='lightcoral')
        plt.title('Order Count by Category')
        plt.xticks(rotation=45)
        
        plt.subplot(2, 2, 3)
        category_aov = self.df.groupby('Category')['Amount'].mean().sort_values(ascending=False)
        category_aov.plot(kind='bar', color='lightgreen')
        plt.title('Average Order Value by Category')
        plt.xticks(rotation=45)
        
        plt.subplot(2, 2, 4)
        category_qty = self.df.groupby('Category')['Qty'].sum().sort_values(ascending=False)
        category_qty.plot(kind='bar', color='gold')
        plt.title('Total Quantity by Category')
        plt.xticks(rotation=45)
        
        plt.tight_layout()
        plt.show()
        
    def geographical_analysis(self):
        """Detailed geographical analysis"""
        print("\n📍 GEOGRAPHICAL ANALYSIS")
        print("-"*40)
        
        # State analysis
        state_stats = self.df.groupby('ship-state').agg({
            'Amount': ['sum', 'count'],
            'Qty': 'sum'
        }).round(2)
        
        state_stats.columns = ['Total Revenue', 'Order Count', 'Total Quantity']
        state_stats = state_stats.sort_values('Total Revenue', ascending=False)
        
        print("TOP 10 STATES BY REVENUE:")
        print(state_stats.head(10))
        
        # City analysis
        city_stats = self.df.groupby('ship-city').agg({
            'Amount': ['sum', 'count'],
            'Qty': 'sum'
        }).round(2)
        
        city_stats.columns = ['Total Revenue', 'Order Count', 'Total Quantity']
        city_stats = city_stats.sort_values('Total Revenue', ascending=False)
        
        print("\nTOP 10 CITIES BY REVENUE:")
        print(city_stats.head(10))
        
        # Visualization
        plt.figure(figsize=(15, 10))
        
        plt.subplot(2, 2, 1)
        top_states = self.df.groupby('ship-state')['Amount'].sum().sort_values(ascending=False).head(10)
        top_states.plot(kind='barh', color='purple')
        plt.title('Top 10 States by Revenue')
        
        plt.subplot(2, 2, 2)
        top_cities = self.df.groupby('ship-city')['Amount'].sum().sort_values(ascending=False).head(10)
        top_cities.plot(kind='barh', color='orange')
        plt.title('Top 10 Cities by Revenue')
        
        plt.subplot(2, 2, 3)
        state_orders = self.df.groupby('ship-state')['Order ID'].count().sort_values(ascending=False).head(10)
        state_orders.plot(kind='barh', color='teal')
        plt.title('Top 10 States by Order Count')
        
        plt.subplot(2, 2, 4)
        # Revenue distribution for top 5 states
        top5_states = top_states.head(5)
        plt.pie(top5_states.values, labels=top5_states.index, autopct='%1.1f%%')
        plt.title('Revenue Share - Top 5 States')
        
        plt.tight_layout()
        plt.show()
        
    def temporal_analysis(self):
        """Time-based analysis"""
        print("\n📅 TEMPORAL ANALYSIS")
        print("-"*40)
        
        # Monthly trends
        monthly_stats = self.df.groupby(['Year', 'Month']).agg({
            'Amount': 'sum',
            'Qty': 'sum',
            'Order ID': 'count'
        }).round(2)
        
        monthly_stats.columns = ['Total Revenue', 'Total Quantity', 'Order Count']
        monthly_stats = monthly_stats.sort_values(['Year', 'Month'])
        
        print("MONTHLY SALES TRENDS:")
        print(monthly_stats.tail(12))
        
        # Daily patterns
        self.df['DayOfWeek'] = self.df['Date'].dt.day_name()
        daily_stats = self.df.groupby('DayOfWeek').agg({
            'Amount': 'sum',
            'Order ID': 'count'
        }).round(2)
        
        daily_stats.columns = ['Total Revenue', 'Order Count']
        print("\nSALES BY DAY OF WEEK:")
        print(daily_stats)
        
        # Visualization
        plt.figure(figsize=(15, 10))
        
        plt.subplot(2, 2, 1)
        monthly_revenue = monthly_stats['Total Revenue']
        monthly_revenue.plot(kind='line', marker='o')
        plt.title('Monthly Revenue Trend')
        plt.xticks(rotation=45)
        
        plt.subplot(2, 2, 2)
        monthly_orders = monthly_stats['Order Count']
        monthly_orders.plot(kind='line', marker='s', color='red')
        plt.title('Monthly Order Count Trend')
        plt.xticks(rotation=45)
        
        plt.subplot(2, 2, 3)
        daily_stats['Total Revenue'].plot(kind='bar', color='green')
        plt.title('Revenue by Day of Week')
        plt.xticks(rotation=45)
        
        plt.subplot(2, 2, 4)
        status_counts = self.df['Status'].value_counts()
        plt.pie(status_counts.values, labels=status_counts.index, autopct='%1.1f%%')
        plt.title('Order Status Distribution')
        
        plt.tight_layout()
        plt.show()
        
    def product_analysis(self):
        """Product-specific analysis"""
        print("\n📦 PRODUCT ANALYSIS")
        print("-"*40)
        
        # Size analysis
        size_stats = self.df.groupby('Size').agg({
            'Amount': ['sum', 'count'],
            'Qty': 'sum'
        }).round(2)
        
        size_stats.columns = ['Total Revenue', 'Order Count', 'Total Quantity']
        size_stats = size_stats.sort_values('Total Revenue', ascending=False)
        
        print("SIZE PERFORMANCE:")
        print(size_stats)
        
        # Fulfillment analysis
        fulfillment_stats = self.df.groupby('Fulfilment').agg({
            'Amount': ['sum', 'count'],
            'Qty': 'sum'
        }).round(2)
        
        fulfillment_stats.columns = ['Total Revenue', 'Order Count', 'Total Quantity']
        print("\nFULFILLMENT ANALYSIS:")
        print(fulfillment_stats)
        
        # Sales channel analysis
        channel_stats = self.df.groupby('Sales Channel').agg({
            'Amount': ['sum', 'count'],
            'Qty': 'sum'
        }).round(2)
        
        channel_stats.columns = ['Total Revenue', 'Order Count', 'Total Quantity']
        print("\nSALES CHANNEL ANALYSIS:")
        print(channel_stats)
        
        # Visualization
        plt.figure(figsize=(15, 10))
        
        plt.subplot(2, 2, 1)
        size_revenue = self.df.groupby('Size')['Amount'].sum().sort_values(ascending=False)
        size_revenue.plot(kind='bar', color='lightblue')
        plt.title('Revenue by Size')
        plt.xticks(rotation=45)
        
        plt.subplot(2, 2, 2)
        size_counts = self.df['Size'].value_counts()
        size_counts.plot(kind='bar', color='lightcoral')
        plt.title('Order Count by Size')
        plt.xticks(rotation=45)
        
        plt.subplot(2, 2, 3)
        fulfillment_revenue = self.df.groupby('Fulfilment')['Amount'].sum()
        fulfillment_revenue.plot(kind='pie', autopct='%1.1f%%')
        plt.title('Revenue by Fulfillment Method')
        
        plt.subplot(2, 2, 4)
        channel_revenue = self.df.groupby('Sales Channel')['Amount'].sum()
        channel_revenue.plot(kind='bar', color='orange')
        plt.title('Revenue by Sales Channel')
        
        plt.tight_layout()
        plt.show()
        
    def fulfillment_analysis(self):
        """Detailed fulfillment analysis"""
        print("\n🚚 FULFILLMENT ANALYSIS")
        print("-"*40)
        
        fulfillment_stats = self.df.groupby('Fulfilment').agg({
            'Amount': ['sum', 'mean', 'count'],
            'Qty': 'sum'
        }).round(2)
        
        fulfillment_stats.columns = ['Total Revenue', 'Avg Order Value', 'Order Count', 'Total Quantity']
        print(fulfillment_stats)
        
        # Courier status analysis
        courier_stats = self.df['Courier Status'].value_counts()
        print("\nCOURIER STATUS DISTRIBUTION:")
        print(courier_stats)
        
        # B2B vs B2C analysis
        b2b_stats = self.df.groupby('B2B').agg({
            'Amount': ['sum', 'mean', 'count'],
            'Qty': 'sum'
        }).round(2)
        
        b2b_stats.columns = ['Total Revenue', 'Avg Order Value', 'Order Count', 'Total Quantity']
        b2b_stats.index = ['B2C', 'B2B']
        print("\nB2B vs B2C ANALYSIS:")
        print(b2b_stats)
        
    def revenue_analysis(self):
        """Detailed revenue analysis"""
        print("\n💰 REVENUE ANALYSIS")
        print("-"*40)
        
        # Revenue metrics
        total_revenue = self.df['Amount'].sum()
        avg_revenue_per_order = self.df['Amount'].mean()
        median_revenue = self.df['Amount'].median()
        
        print(f"Total Revenue: ₹{total_revenue:,.2f}")
        print(f"Average Revenue per Order: ₹{avg_revenue_per_order:.2f}")
        print(f"Median Revenue per Order: ₹{median_revenue:.2f}")
        
        # Revenue distribution
        print("\nREVENUE DISTRIBUTION:")
        print(self.df['Amount'].describe())
        
        # High-value orders
        high_value_threshold = self.df['Amount'].quantile(0.9)
        high_value_orders = self.df[self.df['Amount'] >= high_value_threshold]
        
        print(f"\nHIGH-VALUE ORDERS (Top 10%):")
        print(f"Threshold: ₹{high_value_threshold:.2f}")
        print(f"Count: {len(high_value_orders):,}")
        print(f"Total Revenue: ₹{high_value_orders['Amount'].sum():,.2f}")
        print(f"Percentage of Total Revenue: {(high_value_orders['Amount'].sum() / total_revenue) * 100:.1f}%")
        
        # Revenue visualization
        plt.figure(figsize=(15, 10))
        
        plt.subplot(2, 2, 1)
        plt.hist(self.df['Amount'], bins=50, alpha=0.7, color='blue')
        plt.title('Revenue Distribution')
        plt.xlabel('Revenue (₹)')
        plt.ylabel('Frequency')
        
        plt.subplot(2, 2, 2)
        monthly_revenue = self.df.groupby(['Year', 'Month'])['Amount'].sum()
        monthly_revenue.plot(kind='line', marker='o')
        plt.title('Monthly Revenue Trend')
        plt.xticks(rotation=45)
        
        plt.subplot(2, 2, 3)
        category_revenue = self.df.groupby('Category')['Amount'].sum().sort_values(ascending=False)
        category_revenue.plot(kind='bar', color='green')
        plt.title('Revenue by Category')
        plt.xticks(rotation=45)
        
        plt.subplot(2, 2, 4)
        state_revenue = self.df.groupby('ship-state')['Amount'].sum().sort_values(ascending=False).head(10)
        state_revenue.plot(kind='barh', color='purple')
        plt.title('Top 10 States by Revenue')
        
        plt.tight_layout()
        plt.show()
        
    def custom_analysis(self):
        """Allow user to perform custom analysis"""
        print("\n🎯 CUSTOM ANALYSIS")
        print("-"*40)
        
        print("Available columns:")
        for i, col in enumerate(self.df.columns):
            print(f"{i+1}. {col}")
        
        try:
            choice = input("\nEnter column number to analyze: ")
            col_index = int(choice) - 1
            if 0 <= col_index < len(self.df.columns):
                column = self.df.columns[col_index]
                print(f"\nAnalyzing: {column}")
                
                if self.df[column].dtype in ['object', 'bool']:
                    # Categorical analysis
                    value_counts = self.df[column].value_counts()
                    print(f"\nValue Counts for {column}:")
                    print(value_counts)
                    
                    # Revenue by category
                    if column != 'Amount':
                        revenue_by_category = self.df.groupby(column)['Amount'].sum().sort_values(ascending=False)
                        print(f"\nRevenue by {column}:")
                        print(revenue_by_category.head(10))
                        
                else:
                    # Numerical analysis
                    print(f"\nStatistics for {column}:")
                    print(self.df[column].describe())
                    
                    # Correlation with revenue
                    if column != 'Amount':
                        correlation = self.df[column].corr(self.df['Amount'])
                        print(f"\nCorrelation with Revenue: {correlation:.3f}")
            else:
                print("Invalid column number!")
        except ValueError:
            print("Invalid input!")
            
    def generate_full_report(self):
        """Generate comprehensive report"""
        print("\n📋 GENERATING COMPREHENSIVE REPORT")
        print("-"*40)
        
        # Basic statistics
        total_revenue = self.df['Amount'].sum()
        total_orders = len(self.df)
        total_quantity = self.df['Qty'].sum()
        avg_order_value = self.df['Amount'].mean()
        
        # Top performers
        best_category = self.df.groupby('Category')['Amount'].sum().idxmax()
        best_state = self.df.groupby('ship-state')['Amount'].sum().idxmax()
        best_city = self.df.groupby('ship-city')['Amount'].sum().idxmax()
        popular_size = self.df.groupby('Size')['Qty'].sum().idxmax()
        
        # Cancellation rate
        cancellation_rate = (self.df['Status'] == 'Cancelled').mean() * 100
        
        # B2B vs B2C
        b2b_revenue = self.df[self.df['B2B'] == True]['Amount'].sum()
        b2c_revenue = self.df[self.df['B2B'] == False]['Amount'].sum()
        
        print("📊 AMAZON SALES PERFORMANCE REPORT")
        print("="*50)
        print(f"📅 Analysis Period: {self.df['Date'].min().strftime('%Y-%m-%d')} to {self.df['Date'].max().strftime('%Y-%m-%d')}")
        print(f"\n💰 FINANCIAL METRICS:")
        print(f"   Total Revenue: ₹{total_revenue:,.2f}")
        print(f"   Total Orders: {total_orders:,}")
        print(f"   Total Quantity: {total_quantity:,}")
        print(f"   Average Order Value: ₹{avg_order_value:.2f}")
        
        print(f"\n🏆 TOP PERFORMERS:")
        print(f"   Best Category: {best_category}")
        print(f"   Best State: {best_state}")
        print(f"   Best City: {best_city}")
        print(f"   Most Popular Size: {popular_size}")
        
        print(f"\n📈 OPERATIONAL METRICS:")
        print(f"   Cancellation Rate: {cancellation_rate:.1f}%")
        print(f"   B2B Revenue: ₹{b2b_revenue:,.2f} ({(b2b_revenue/total_revenue)*100:.1f}%)")
        print(f"   B2C Revenue: ₹{b2c_revenue:,.2f} ({(b2c_revenue/total_revenue)*100:.1f}%)")
        
        print(f"\n🎯 KEY INSIGHTS:")
        print(f"   • Average daily orders: {total_orders / len(self.df['Date'].unique()):.0f}")
        print(f"   • Average daily revenue: ₹{total_revenue / len(self.df['Date'].unique()):,.2f}")
        print(f"   • Average quantity per order: {total_quantity / total_orders:.1f}")
        
        # Save report to file
        report_content = f"""
AMAZON SALES PERFORMANCE REPORT
Generated on: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}

ANALYSIS PERIOD
{self.df['Date'].min().strftime('%Y-%m-%d')} to {self.df['Date'].max().strftime('%Y-%m-%d')}

FINANCIAL METRICS
Total Revenue: ₹{total_revenue:,.2f}
Total Orders: {total_orders:,}
Total Quantity: {total_quantity:,}
Average Order Value: ₹{avg_order_value:.2f}

TOP PERFORMERS
Best Category: {best_category}
Best State: {best_state}
Best City: {best_city}
Most Popular Size: {popular_size}

OPERATIONAL METRICS
Cancellation Rate: {cancellation_rate:.1f}%
B2B Revenue: ₹{b2b_revenue:,.2f} ({(b2b_revenue/total_revenue)*100:.1f}%)
B2C Revenue: ₹{b2c_revenue:,.2f} ({(b2c_revenue/total_revenue)*100:.1f}%)

KEY INSIGHTS
Average daily orders: {total_orders / len(self.df['Date'].unique()):.0f}
Average daily revenue: ₹{total_revenue / len(self.df['Date'].unique()):,.2f}
Average quantity per order: {total_quantity / total_orders:.1f}
"""
        
        with open('sales_performance_report.txt', 'w') as f:
            f.write(report_content)
        
        print(f"\n📄 Report saved to: sales_performance_report.txt")
        
    def run(self):
        """Run the interactive dashboard"""
        while True:
            self.display_menu()
            
            try:
                choice = input("\nEnter your choice (0-9): ")
                
                if choice == '0':
                    print("👋 Thank you for using the Amazon Sales Dashboard!")
                    break
                elif choice == '1':
                    self.overview_statistics()
                elif choice == '2':
                    self.category_analysis()
                elif choice == '3':
                    self.geographical_analysis()
                elif choice == '4':
                    self.temporal_analysis()
                elif choice == '5':
                    self.product_analysis()
                elif choice == '6':
                    self.fulfillment_analysis()
                elif choice == '7':
                    self.revenue_analysis()
                elif choice == '8':
                    self.custom_analysis()
                elif choice == '9':
                    self.generate_full_report()
                else:
                    print("❌ Invalid choice! Please enter a number between 0-9.")
                
                input("\nPress Enter to continue...")
                
            except KeyboardInterrupt:
                print("\n\n👋 Dashboard interrupted. Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}")
                input("Press Enter to continue...")

def main():
    """Main function to run interactive dashboard"""
    print("🚀 Starting Amazon Sales Interactive Dashboard...")
    
    # Initialize analyzer and dashboard
    analyzer = AmazonSalesAnalyzer('Amazon Sale Report.csv')
    dashboard = InteractiveDashboard(analyzer)
    
    # Run dashboard
    dashboard.run()

if __name__ == "__main__":
    main()
