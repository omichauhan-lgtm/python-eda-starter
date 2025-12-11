import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from typing import Optional, List, Dict
from pathlib import Path

# Configure aesthetics for professional output
sns.set_theme(style="whitegrid", palette="viridis")
plt.rcParams['figure.figsize'] = (12, 6)

class ECommerceAnalyzer:
    """
    A professional-grade Analysis class for E-commerce datasets.
    Demonstrates best practices in OOP, typing, and modular EDA.
    """
    
    def __init__(self, data_path: str):
        self.data_path = Path(data_path)
        self.df: Optional[pd.DataFrame] = None
        self.summary_stats: Dict = {}
        
    def load_data(self) -> None:
        """Loads data from CSV with robust error handling."""
        try:
            self.df = pd.read_csv(self.data_path)
            # Parse dates immediately
            if 'order_date' in self.df.columns:
                self.df['order_date'] = pd.to_datetime(self.df['order_date'])
            print(f"✅ Data loaded successfully. Shape: {self.df.shape}")
        except FileNotFoundError:
            raise FileNotFoundError(f"❌ File not found at {self.data_path}. Please run generate_dataset.py first.")

    def clean_data(self) -> None:
        """
        Performs advanced data cleaning:
        - Removes duplicates
        - Handles missing values
        - Fixes negative prices (logic error)
        - Removes statistical outliers
        """
        if self.df is None:
            raise ValueError("Data not loaded.")
            
        initial_rows = len(self.df)
        
        # 1. Remove Duplicates
        self.df.drop_duplicates(inplace=True)
        
        # 2. Fix Negative Prices (Business Logic)
        self.df['price_per_unit'] = self.df['price_per_unit'].abs()
        
        # 3. Handle Missing Values
        # Drop rows where critical business metrics are missing
        self.df.dropna(subset=['order_date', 'total_amount', 'customer_id'], inplace=True)
        
        # 4. Filter Outliers (Z-Score method for 'total_amount')
        from scipy import stats
        self.df = self.df[(np.abs(stats.zscore(self.df['total_amount'])) < 3)]
        
        final_rows = len(self.df)
        print(f"🧹 Data cleaned. Rows removed: {initial_rows - final_rows}")
        
    def generate_summary_stats(self) -> None:
        """Calculates key business metrics."""
        self.summary_stats = {
            'total_revenue': self.df['total_amount'].sum(),
            'avg_order_value': self.df['total_amount'].mean(),
            'top_category': self.df['product_category'].mode()[0],
            'unique_customers': self.df['customer_id'].nunique()
        }
        print("\n📊 Key Metrics:")
        for k, v in self.summary_stats.items():
            if isinstance(v, (int, float)):
                print(f"  - {k.replace('_', ' ').title()}: {v:,.2f}")
            else:
                print(f"  - {k.replace('_', ' ').title()}: {v}")
            
    def visualize_trends(self, output_dir: str = './plots') -> None:
        """Generates professional visualizations."""
        Path(output_dir).mkdir(exist_ok=True)
        
        # 1. Monthly Revenue Trend
        plt.figure()
        monthly_sales = self.df.set_index('order_date').resample('M')['total_amount'].sum()
        ax = sns.lineplot(data=monthly_sales, marker='o', linewidth=2.5)
        ax.set_title("Monthly Revenue Trend (2024)", fontsize=16, fontweight='bold')
        ax.set_ylabel("Revenue ($)")
        plt.savefig(f"{output_dir}/revenue_trend.png")
        plt.close()
        
        # 2. Category Distribution (Boxplot for Price Variance)
        plt.figure()
        ax = sns.boxplot(x='total_amount', y='product_category', data=self.df)
        ax.set_title("Order Value Distribution by Category", fontsize=16, fontweight='bold')
        plt.savefig(f"{output_dir}/category_distribution.png")
        plt.close()
        
        # 3. Correlation Heatmap
        plt.figure(figsize=(10, 8))
        numeric_df = self.df.select_dtypes(include=[np.number])
        corr = numeric_df.corr()
        sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
        plt.title("Feature Correlation Matrix", fontsize=16, fontweight='bold')
        plt.savefig(f"{output_dir}/correlation_heatmap.png")
        plt.close()
        
        print(f"📈 Visualizations saved to {output_dir}/")

if __name__ == "__main__":
    analyzer = ECommerceAnalyzer('./data/ecommerce_sales_raw.csv')
    analyzer.load_data()
    analyzer.clean_data()
    analyzer.generate_summary_stats()
    analyzer.visualize_trends()
