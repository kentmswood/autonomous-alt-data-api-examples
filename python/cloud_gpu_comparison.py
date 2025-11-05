"""
Cloud GPU Price Comparison Tool
Compare GPU prices across different cloud providers to find the best deal.
"""

import requests
import os
from typing import List, Dict, Any
import pandas as pd


API_BASE_URL = "https://autonomous-alt-data-api-factory.p.rapidapi.com"
API_KEY = os.getenv("RAPIDAPI_KEY", "your-api-key-here")

HEADERS = {
    "X-RapidAPI-Key": API_KEY,
    "X-RapidAPI-Host": "autonomous-alt-data-api-factory.p.rapidapi.com"
}


def get_all_provider_prices(gpu_type: str = "A100", limit: int = 50) -> List[Dict[str, Any]]:
    """
    Get GPU prices from all cloud providers.
    
    Args:
        gpu_type: GPU type to search for
        limit: Maximum results per provider
    
    Returns:
        List of all GPU price records
    """
    url = f"{API_BASE_URL}/v1/cloud-gpu/prices"
    providers = ["AWS", "Google Cloud", "Azure", "Oracle Cloud"]
    all_prices = []
    
    for provider in providers:
        params = {
            "provider": provider,
            "gpu_type": gpu_type,
            "limit": limit
        }
        
        try:
            response = requests.get(url, headers=HEADERS, params=params)
            response.raise_for_status()
            data = response.json()
            
            if data.get("success"):
                all_prices.extend(data["data"])
                print(f"✅ Retrieved {len(data['data'])} records from {provider}")
        except Exception as e:
            print(f"❌ Error fetching {provider}: {e}")
    
    return all_prices


def compare_prices(gpu_type: str = "A100") -> pd.DataFrame:
    """
    Compare GPU prices across all providers and return as DataFrame.
    
    Args:
        gpu_type: GPU type to compare
    
    Returns:
        DataFrame with price comparison
    """
    print(f"🔍 Comparing {gpu_type} GPU prices across all providers...")
    print()
    
    prices = get_all_provider_prices(gpu_type)
    
    if not prices:
        print("❌ No prices found")
        return pd.DataFrame()
    
    # Convert to DataFrame
    df = pd.DataFrame(prices)
    
    # Calculate price per GPU
    df['price_per_gpu'] = df['price_per_hour'] / df['gpu_count']
    
    # Sort by price per GPU
    df = df.sort_values('price_per_gpu')
    
    return df


def find_cheapest_instance(gpu_type: str = "A100", min_gpus: int = 1) -> Dict[str, Any]:
    """
    Find the cheapest GPU instance for a given GPU type.
    
    Args:
        gpu_type: GPU type to search for
        min_gpus: Minimum number of GPUs required
    
    Returns:
        Cheapest instance details
    """
    df = compare_prices(gpu_type)
    
    if df.empty:
        return {}
    
    # Filter by minimum GPUs
    df_filtered = df[df['gpu_count'] >= min_gpus]
    
    if df_filtered.empty:
        print(f"❌ No instances found with at least {min_gpus} GPUs")
        return {}
    
    # Get cheapest
    cheapest = df_filtered.iloc[0]
    
    return cheapest.to_dict()


def print_comparison_table(gpu_type: str = "A100", top_n: int = 10):
    """
    Print a formatted comparison table of GPU prices.
    
    Args:
        gpu_type: GPU type to compare
        top_n: Number of top results to show
    """
    df = compare_prices(gpu_type)
    
    if df.empty:
        return
    
    # Select top N
    df_top = df.head(top_n)
    
    # Format output
    print(f"\n💰 Top {top_n} Cheapest {gpu_type} Instances:")
    print("=" * 80)
    print(f"{'Provider':<15} {'Instance Type':<25} {'GPUs':<8} {'Price/Hour':<15} {'Price/GPU':<15}")
    print("-" * 80)
    
    for _, row in df_top.iterrows():
        print(f"{row['provider']:<15} "
              f"{row['instance_type']:<25} "
              f"{int(row['gpu_count']):<8} "
              f"${row['price_per_hour']:<14.2f} "
              f"${row['price_per_gpu']:<14.2f}")
    
    print("=" * 80)
    print()


def main():
    """Run comparison examples."""
    print("=" * 80)
    print("Cloud GPU Price Comparison Tool")
    print("=" * 80)
    print()
    
    # Compare A100 prices
    print("📊 Comparing A100 GPU prices...")
    print_comparison_table("A100", top_n=10)
    
    # Find cheapest single GPU instance
    print("🔍 Finding cheapest single A100 instance...")
    cheapest = find_cheapest_instance("A100", min_gpus=1)
    if cheapest:
        print(f"✅ Cheapest: {cheapest['provider']} - {cheapest['instance_type']}")
        print(f"   Price: ${cheapest['price_per_hour']}/hour (${cheapest['price_per_gpu']:.2f} per GPU)")
        print()
    
    # Compare V100 prices
    print("📊 Comparing V100 GPU prices...")
    print_comparison_table("V100", top_n=5)
    
    print("=" * 80)
    print("✅ Comparison complete!")
    print("=" * 80)


if __name__ == "__main__":
    main()

