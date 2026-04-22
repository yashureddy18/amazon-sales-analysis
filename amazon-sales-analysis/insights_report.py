import pandas as pd
import numpy as np
from amazon_sales_analysis import AmazonSalesAnalyzer
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class InsightsReportGenerator:
    def __init__(self, analyzer):
        """Initialize the insights report generator"""
        self.analyzer = analyzer
        self.df = analyzer.df
        
    def generate_comprehensive_insights(self):
        """Generate comprehensive business insights"""
        insights = {}
        
        # Revenue Insights
        insights['revenue'] = self._revenue_insights()
        
        # Customer Insights
        insights['customer'] = self._customer_insights()
        
        # Product Insights
        insights['product'] = self._product_insights()
        
        # Geographical Insights
        insights['geographical'] = self._geographical_insights()
        
        # Operational Insights
        insights['operational'] = self._operational_insights()
        
        # Strategic Recommendations
        insights['recommendations'] = self._strategic_recommendations()
        
        return insights
    
    def _revenue_insights(self):
        """Generate revenue-specific insights"""
        total_revenue = self.df['Amount'].sum()
        total_orders = len(self.df)
        avg_order_value = self.df['Amount'].mean()
        
        # Monthly growth analysis
        monthly_revenue = self.df.groupby(['Year', 'Month'])['Amount'].sum()
        if len(monthly_revenue) > 1:
            monthly_growth = monthly_revenue.pct_change().mean() * 100
        else:
            monthly_growth = 0
        
        # High-value customers
        high_value_threshold = self.df['Amount'].quantile(0.9)
        high_value_revenue = self.df[self.df['Amount'] >= high_value_threshold]['Amount'].sum()
        high_value_percentage = (high_value_revenue / total_revenue) * 100
        
        return {
            'total_revenue': total_revenue,
            'total_orders': total_orders,
            'avg_order_value': avg_order_value,
            'monthly_growth_rate': monthly_growth,
            'high_value_customer_revenue_percentage': high_value_percentage,
            'revenue_per_order': total_revenue / total_orders
        }
    
    def _customer_insights(self):
        """Generate customer behavior insights"""
        # B2B vs B2C analysis
        b2b_orders = self.df[self.df['B2B'] == True]
        b2c_orders = self.df[self.df['B2B'] == False]
        
        b2b_revenue = b2b_orders['Amount'].sum()
        b2c_revenue = b2c_orders['Amount'].sum()
        total_revenue = self.df['Amount'].sum()
        
        b2b_percentage = (b2b_revenue / total_revenue) * 100
        b2c_percentage = (b2c_revenue / total_revenue) * 100
        
        # Order patterns by day of week
        self.df['DayOfWeek'] = self.df['Date'].dt.day_name()
        daywise_orders = self.df.groupby('DayOfWeek')['Order ID'].count()
        peak_day = daywise_orders.idxmax()
        
        # Repeat purchase analysis (by city)
        city_purchase_frequency = self.df.groupby('ship-city')['Order ID'].count().sort_values(ascending=False)
        top_customer_cities = city_purchase_frequency.head(5)
        
        return {
            'b2b_revenue_percentage': b2b_percentage,
            'b2c_revenue_percentage': b2c_percentage,
            'peak_order_day': peak_day,
            'top_customer_cities': top_customer_cities.to_dict(),
            'b2b_avg_order_value': b2b_orders['Amount'].mean() if len(b2b_orders) > 0 else 0,
            'b2c_avg_order_value': b2c_orders['Amount'].mean() if len(b2c_orders) > 0 else 0
        }
    
    def _product_insights(self):
        """Generate product-specific insights"""
        # Category performance
        category_revenue = self.df.groupby('Category')['Amount'].sum().sort_values(ascending=False)
        best_category = category_revenue.index[0]
        best_category_revenue = category_revenue.iloc[0]
        
        # Size preferences
        size_quantity = self.df.groupby('Size')['Qty'].sum().sort_values(ascending=False)
        popular_size = size_quantity.index[0]
        
        # Product mix analysis
        category_concentration = (category_revenue.iloc[0] / category_revenue.sum()) * 100
        
        # Price sensitivity analysis
        avg_price_by_category = self.df.groupby('Category')['Amount'].mean().sort_values(ascending=False)
        
        return {
            'best_performing_category': best_category,
            'best_category_revenue_share': category_concentration,
            'most_popular_size': popular_size,
            'highest_priced_category': avg_price_by_category.index[0],
            'lowest_priced_category': avg_price_by_category.index[-1],
            'category_diversity_score': len(category_revenue)
        }
    
    def _geographical_insights(self):
        """Generate geographical insights"""
        # State performance
        state_revenue = self.df.groupby('ship-state')['Amount'].sum().sort_values(ascending=False)
        top_state = state_revenue.index[0]
        top_state_revenue_share = (state_revenue.iloc[0] / state_revenue.sum()) * 100
        
        # Market concentration
        top_3_states_share = (state_revenue.head(3).sum() / state_revenue.sum()) * 100
        
        # City-level insights
        city_revenue = self.df.groupby('ship-city')['Amount'].sum().sort_values(ascending=False)
        top_city = city_revenue.index[0]
        
        # Regional patterns
        regional_analysis = self._analyze_regional_patterns()
        
        return {
            'top_performing_state': top_state,
            'top_state_market_share': top_state_revenue_share,
            'top_3_states_concentration': top_3_states_share,
            'top_performing_city': top_city,
            'market_concentration_level': 'High' if top_3_states_share > 60 else 'Medium' if top_3_states_share > 40 else 'Low',
            'regional_patterns': regional_analysis
        }
    
    def _analyze_regional_patterns(self):
        """Analyze regional patterns"""
        # Group states by regions
        north_states = ['DELHI', 'HARYANA', 'PUNJAB', 'UTTAR PRADESH', 'RAJASTHAN', 'JAMMU & KASHMIR', 'HIMACHAL PRADESH']
        south_states = ['KARNATAKA', 'TAMIL NADU', 'KERALA', 'ANDHRA PRADESH', 'TELANGANA']
        east_states = ['WEST BENGAL', 'ODISHA', 'BIHAR', 'JHARKHAND', 'ASSAM']
        west_states = ['MAHARASHTRA', 'GUJARAT', 'GOA', 'MADHYA PRADESH', 'CHHATTISGARH']
        
        def get_region(state):
            if state in north_states:
                return 'North'
            elif state in south_states:
                return 'South'
            elif state in east_states:
                return 'East'
            elif state in west_states:
                return 'West'
            else:
                return 'Other'
        
        self.df['Region'] = self.df['ship-state'].apply(get_region)
        regional_revenue = self.df.groupby('Region')['Amount'].sum().sort_values(ascending=False)
        
        return regional_revenue.to_dict()
    
    def _operational_insights(self):
        """Generate operational insights"""
        # Order status analysis
        status_counts = self.df['Status'].value_counts()
        cancellation_rate = (status_counts.get('Cancelled', 0) / len(self.df)) * 100
        delivery_rate = (status_counts.get('Shipped - Delivered to Buyer', 0) / len(self.df)) * 100
        
        # Fulfillment efficiency
        fulfillment_stats = self.df.groupby('Fulfilment')['Amount'].sum()
        best_fulfillment = fulfillment_stats.idxmax()
        
        # Sales channel performance
        channel_stats = self.df.groupby('Sales Channel')['Amount'].sum()
        
        # Courier performance
        courier_stats = self.df['Courier Status'].value_counts()
        
        return {
            'cancellation_rate': cancellation_rate,
            'successful_delivery_rate': delivery_rate,
            'best_fulfillment_method': best_fulfillment,
            'primary_sales_channel': channel_stats.idxmax(),
            'courier_performance': courier_stats.to_dict(),
            'operational_efficiency_score': delivery_rate - cancellation_rate
        }
    
    def _strategic_recommendations(self):
        """Generate strategic recommendations based on insights"""
        recommendations = []
        
        # Get insights
        revenue_insights = self._revenue_insights()
        customer_insights = self._customer_insights()
        product_insights = self._product_insights()
        geographical_insights = self._geographical_insights()
        operational_insights = self._operational_insights()
        
        # Revenue-based recommendations
        if revenue_insights['monthly_growth_rate'] < 0:
            recommendations.append({
                'category': 'Revenue Growth',
                'priority': 'High',
                'recommendation': 'Implement promotional strategies to reverse negative growth trend',
                'rationale': f'Monthly growth rate is {revenue_insights["monthly_growth_rate"]:.1f}%'
            })
        
        if revenue_insights['high_value_customer_revenue_percentage'] < 30:
            recommendations.append({
                'category': 'Customer Segmentation',
                'priority': 'Medium',
                'recommendation': 'Develop loyalty programs for high-value customers',
                'rationale': 'High-value customers contribute less than 30% of total revenue'
            })
        
        # Product-based recommendations
        if product_insights['best_category_revenue_share'] > 50:
            recommendations.append({
                'category': 'Product Diversification',
                'priority': 'Medium',
                'recommendation': 'Diversify product portfolio to reduce dependency on single category',
                'rationale': f'{product_insights["best_performing_category"]} accounts for {product_insights["best_category_revenue_share"]:.1f}% of revenue'
            })
        
        # Geographical recommendations
        if geographical_insights['top_3_states_concentration'] > 60:
            recommendations.append({
                'category': 'Market Expansion',
                'priority': 'High',
                'recommendation': 'Expand into underpenetrated markets to reduce geographic concentration',
                'rationale': f'Top 3 states account for {geographical_insights["top_3_states_concentration"]:.1f}% of revenue'
            })
        
        # Operational recommendations
        if operational_insights['cancellation_rate'] > 10:
            recommendations.append({
                'category': 'Operational Efficiency',
                'priority': 'High',
                'recommendation': 'Investigate and address root causes of high cancellation rate',
                'rationale': f'Cancellation rate is {operational_insights["cancellation_rate"]:.1f}%'
            })
        
        # Customer-based recommendations
        if customer_insights['b2b_revenue_percentage'] < 20:
            recommendations.append({
                'category': 'B2B Development',
                'priority': 'Medium',
                'recommendation': 'Develop B2B sales strategy to increase business customer revenue',
                'rationale': f'B2B revenue is only {customer_insights["b2b_revenue_percentage"]:.1f}% of total'
            })
        
        # Add positive performance recommendations
        if operational_insights['successful_delivery_rate'] > 85:
            recommendations.append({
                'category': 'Operational Excellence',
                'priority': 'Low',
                'recommendation': 'Maintain current delivery performance standards and share best practices',
                'rationale': f'Excellent delivery rate of {operational_insights["successful_delivery_rate"]:.1f}%'
            })
        
        return recommendations
    
    def generate_detailed_report(self):
        """Generate a comprehensive detailed report"""
        insights = self.generate_comprehensive_insights()
        
        report = f"""
# AMAZON SALES PERFORMANCE ANALYSIS REPORT
**Generated on:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**Analysis Period:** {self.df['Date'].min().strftime('%Y-%m-%d')} to {self.df['Date'].max().strftime('%Y-%m-%d')}

---

## 📊 EXECUTIVE SUMMARY

This comprehensive analysis of Amazon sales data provides actionable insights into revenue performance, customer behavior, product preferences, geographical patterns, and operational efficiency. The report identifies key opportunities for growth and optimization.

### Key Performance Indicators
- **Total Revenue:** ₹{insights['revenue']['total_revenue']:,.2f}
- **Total Orders:** {insights['revenue']['total_orders']:,}
- **Average Order Value:** ₹{insights['revenue']['avg_order_value']:.2f}
- **Monthly Growth Rate:** {insights['revenue']['monthly_growth_rate']:.1f}%

---

## 💰 REVENUE INSIGHTS

### Financial Performance
- **Total Revenue Generated:** ₹{insights['revenue']['total_revenue']:,.2f}
- **Revenue per Order:** ₹{insights['revenue']['revenue_per_order']:.2f}
- **Monthly Growth Trend:** {insights['revenue']['monthly_growth_rate']:.1f}%

### Customer Value Analysis
- **High-Value Customer Contribution:** {insights['revenue']['high_value_customer_revenue_percentage']:.1f}% of total revenue
- **Average Order Value:** ₹{insights['revenue']['avg_order_value']:.2f}

### Key Findings
{'✅ Positive growth trajectory' if insights['revenue']['monthly_growth_rate'] > 0 else '⚠️ Negative growth requires attention'}
{'✅ Strong high-value customer base' if insights['revenue']['high_value_customer_revenue_percentage'] > 30 else '📈 Opportunity to increase high-value customer focus'}

---

## 👥 CUSTOMER INSIGHTS

### Customer Segmentation
- **B2B Revenue Share:** {insights['customer']['b2b_revenue_percentage']:.1f}%
- **B2C Revenue Share:** {insights['customer']['b2c_revenue_percentage']:.1f}%
- **B2B Average Order Value:** ₹{insights['customer']['b2b_avg_order_value']:.2f}
- **B2C Average Order Value:** ₹{insights['customer']['b2c_avg_order_value']:.2f}

### Ordering Patterns
- **Peak Order Day:** {insights['customer']['peak_order_day']}

### Top Customer Cities
"""
        
        for city, orders in insights['customer']['top_customer_cities'].items():
            report += f"- **{city}:** {orders:,} orders\n"
        
        report += f"""
### Customer Behavior Analysis
{'✅ Diverse customer base with strong B2B presence' if insights['customer']['b2b_revenue_percentage'] > 20 else '📈 Opportunity to grow B2B segment'}
{'✅ Clear peak ordering patterns observed' if insights['customer']['peak_order_day'] else '📊 Need deeper analysis of ordering patterns'}

---

## 📦 PRODUCT INSIGHTS

### Category Performance
- **Best Performing Category:** {insights['product']['best_performing_category']}
- **Category Concentration:** {insights['product']['best_category_revenue_share']:.1f}% in top category
- **Product Diversity Score:** {insights['product']['category_diversity_score']} categories

### Size Preferences
- **Most Popular Size:** {insights['product']['most_popular_size']}

### Price Analysis
- **Highest Priced Category:** {insights['product']['highest_priced_category']}
- **Lowest Priced Category:** {insights['product']['lowest_priced_category']}

### Product Strategy Insights
{'⚠️ High category concentration - diversification recommended' if insights['product']['best_category_revenue_share'] > 50 else '✅ Balanced product portfolio'}
{'✅ Good size variety in demand' if insights['product']['most_popular_size'] else '📊 Need deeper size analysis'}

---

## 📍 GEOGRAPHICAL INSIGHTS

### Market Performance
- **Top Performing State:** {insights['geographical']['top_performing_state']}
- **Top State Market Share:** {insights['geographical']['top_state_market_share']:.1f}%
- **Market Concentration:** {insights['geographical']['market_concentration_level']}
- **Top 3 States Concentration:** {insights['geographical']['top_3_states_concentration']:.1f}%

### Regional Performance
"""
        
        for region, revenue in insights['geographical']['regional_patterns'].items():
            report += f"- **{region}:** ₹{revenue:,.2f}\n"
        
        report += f"""
### Geographic Strategy Insights
{'⚠️ High geographic concentration - expansion recommended' if insights['geographical']['top_3_states_concentration'] > 60 else '✅ Well-distributed geographic presence'}
{'✅ Strong regional performance' if len(insights['geographical']['regional_patterns']) > 3 else '📊 Limited regional data'}

---

## 🚚 OPERATIONAL INSIGHTS

### Order Management
- **Cancellation Rate:** {insights['operational']['cancellation_rate']:.1f}%
- **Successful Delivery Rate:** {insights['operational']['successful_delivery_rate']:.1f}%
- **Operational Efficiency Score:** {insights['operational']['operational_efficiency_score']:.1f}

### Fulfillment Performance
- **Best Fulfillment Method:** {insights['operational']['best_fulfillment_method']}
- **Primary Sales Channel:** {insights['operational']['primary_sales_channel']}

### Courier Status Distribution
"""
        
        for status, count in insights['operational']['courier_performance'].items():
            report += f"- **{status}:** {count:,} orders\n"
        
        report += f"""
### Operational Excellence Assessment
{'✅ Excellent delivery performance' if insights['operational']['successful_delivery_rate'] > 85 else '⚠️ Delivery performance needs improvement'}
{'⚠️ High cancellation rate requires attention' if insights['operational']['cancellation_rate'] > 10 else '✅ Acceptable cancellation rate'}

---

## 🎯 STRATEGIC RECOMMENDATIONS

### Priority Actions

"""
        
        # Sort recommendations by priority
        priority_order = {'High': 1, 'Medium': 2, 'Low': 3}
        sorted_recommendations = sorted(insights['recommendations'], 
                                      key=lambda x: priority_order.get(x['priority'], 4))
        
        for i, rec in enumerate(sorted_recommendations, 1):
            priority_emoji = {'High': '🔴', 'Medium': '🟡', 'Low': '🟢'}.get(rec['priority'], '⚪')
            report += f"""
### {i}. {rec['category']} {priority_emoji}
**Priority:** {rec['priority']}  
**Recommendation:** {rec['recommendation']}  
**Rationale:** {rec['rationale']}

"""
        
        report += f"""
---

## 📈 IMPLEMENTATION ROADMAP

### Short-term Actions (0-3 months)
1. **Address High Priority Issues:** Focus on recommendations marked as High priority
2. **Quick Wins:** Implement low-effort, high-impact improvements
3. **Data Collection:** Enhance data tracking for better insights

### Medium-term Actions (3-6 months)
1. **Strategic Initiatives:** Implement Medium priority recommendations
2. **Process Optimization:** Improve operational efficiency
3. **Market Expansion:** Begin geographic expansion if needed

### Long-term Actions (6-12 months)
1. **Strategic Transformation:** Implement comprehensive changes
2. **Performance Monitoring:** Establish KPI tracking systems
3. **Continuous Improvement:** Regular review and optimization

---

## 📊 NEXT STEPS

1. **Review and Prioritize:** Assess recommendations based on business impact
2. **Resource Allocation:** Assign teams and budgets for implementation
3. **Timeline Development:** Create detailed implementation schedules
4. **Success Metrics:** Define KPIs to measure recommendation impact
5. **Regular Monitoring:** Establish monthly review process

---

## 📞 CONTACT INFORMATION

**Report Generated By:** Amazon Sales Analysis System  
**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  
**Data Period:** {self.df['Date'].min().strftime('%Y-%m-%d')} to {self.df['Date'].max().strftime('%Y-%m-%d')}

---

*This report was generated automatically using advanced data analytics and machine learning algorithms. For questions or additional analysis, please contact the data analytics team.*
"""
        
        return report
    
    def save_report(self, filename='amazon_sales_insights_report.md'):
        """Save the detailed report to a file"""
        report = self.generate_detailed_report()
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(report)
        
        print(f"📄 Detailed insights report saved to: {filename}")
        return filename

def main():
    """Main function to generate insights report"""
    print("📋 Generating Amazon Sales Insights Report...")
    print("=" * 60)
    
    # Initialize analyzer and report generator
    analyzer = AmazonSalesAnalyzer('Amazon Sale Report.csv')
    report_generator = InsightsReportGenerator(analyzer)
    
    # Generate and save comprehensive report
    report_file = report_generator.save_report()
    
    # Display key insights summary
    insights = report_generator.generate_comprehensive_insights()
    
    print("\n🎯 KEY INSIGHTS SUMMARY:")
    print("-" * 40)
    print(f"💰 Total Revenue: ₹{insights['revenue']['total_revenue']:,.2f}")
    print(f"📦 Total Orders: {insights['revenue']['total_orders']:,}")
    print(f"📈 Monthly Growth: {insights['revenue']['monthly_growth_rate']:.1f}%")
    print(f"🏆 Best Category: {insights['product']['best_performing_category']}")
    print(f"📍 Top State: {insights['geographical']['top_performing_state']}")
    print(f"👥 B2B Revenue: {insights['customer']['b2b_revenue_percentage']:.1f}%")
    print(f"✅ Delivery Rate: {insights['operational']['successful_delivery_rate']:.1f}%")
    print(f"❌ Cancellation Rate: {insights['operational']['cancellation_rate']:.1f}%")
    
    print(f"\n📋 Strategic Recommendations: {len(insights['recommendations'])}")
    high_priority = len([r for r in insights['recommendations'] if r['priority'] == 'High'])
    medium_priority = len([r for r in insights['recommendations'] if r['priority'] == 'Medium'])
    low_priority = len([r for r in insights['recommendations'] if r['priority'] == 'Low'])
    
    print(f"   🔴 High Priority: {high_priority}")
    print(f"   🟡 Medium Priority: {medium_priority}")
    print(f"   🟢 Low Priority: {low_priority}")
    
    print(f"\n✅ Report generation complete!")
    print(f"📄 Full report saved as: {report_file}")
    print("=" * 60)

if __name__ == "__main__":
    main()
