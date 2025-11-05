"""
GPU Supply Monitor
Monitor GPU availability, lead times, and pricing trends.
"""

import requests
import os
from typing import Dict, Any, List
from datetime import datetime


API_BASE_URL = "https://autonomous-alt-data-api-factory.p.rapidapi.com"
API_KEY = os.getenv("RAPIDAPI_KEY", "your-api-key-here")

HEADERS = {
    "X-RapidAPI-Key": API_KEY,
    "X-RapidAPI-Host": "autonomous-alt-data-api-factory.p.rapidapi.com"
}


def check_gpu_availability(gpu_model: str) -> Dict[str, Any]:
    """
    Check availability status for a specific GPU model.
    
    Args:
        gpu_model: GPU model name (e.g., "NVIDIA A100 80GB")
    
    Returns:
        GPU availability information
    """
    url = f"{API_BASE_URL}/v1/gpu-supply"
    params = {"gpu_model": gpu_model, "limit": 10}
    
    try:
        response = requests.get(url, headers=HEADERS, params=params)
        response.raise_for_status()
        data = response.json()
        
        if data.get("success") and data["data"]:
            return data["data"][0]  # Return first result
        return {}
    except Exception as e:
        print(f"❌ Error: {e}")
        return {}


def get_in_stock_gpus(limit: int = 20) -> List[Dict[str, Any]]:
    """
    Get all GPUs that are currently in stock.
    
    Args:
        limit: Maximum number of results
    
    Returns:
        List of in-stock GPUs
    """
    url = f"{API_BASE_URL}/v1/gpu-supply"
    params = {"availability": "in_stock", "limit": limit}
    
    try:
        response = requests.get(url, headers=HEADERS, params=params)
        response.raise_for_status()
        data = response.json()
        
        if data.get("success"):
            return data["data"]
        return []
    except Exception as e:
        print(f"❌ Error: {e}")
        return []


def monitor_price_range(gpu_model: str) -> Dict[str, float]:
    """
    Monitor price range for a GPU model across different suppliers.
    
    Args:
        gpu_model: GPU model name
    
    Returns:
        Dictionary with min, max, and average prices
    """
    url = f"{API_BASE_URL}/v1/gpu-supply"
    params = {"gpu_model": gpu_model, "limit": 50}
    
    try:
        response = requests.get(url, headers=HEADERS, params=params)
        response.raise_for_status()
        data = response.json()
        
        if not data.get("success") or not data["data"]:
            return {}
        
        prices = [item["price_usd"] for item in data["data"] if item.get("price_usd")]
        
        if not prices:
            return {}
        
        return {
            "min": min(prices),
            "max": max(prices),
            "avg": sum(prices) / len(prices),
            "count": len(prices)
        }
    except Exception as e:
        print(f"❌ Error: {e}")
        return {}


def print_supply_status(gpu_model: str):
    """
    Print detailed supply status for a GPU model.
    
    Args:
        gpu_model: GPU model name
    """
    print(f"\n📦 GPU Supply Status: {gpu_model}")
    print("=" * 60)
    
    # Check availability
    availability = check_gpu_availability(gpu_model)
    if availability:
        print(f"✅ Availability: {availability.get('availability', 'Unknown')}")
        if availability.get('price_usd'):
            print(f"💰 Price: ${availability['price_usd']:,.2f}")
        if availability.get('lead_time_days'):
            print(f"⏱️  Lead time: {availability['lead_time_days']} days")
        if availability.get('supplier'):
            print(f"🏪 Supplier: {availability['supplier']}")
    else:
        print("❌ No data available")
    
    # Price range
    price_range = monitor_price_range(gpu_model)
    if price_range:
        print(f"\n💰 Price Range:")
        print(f"   Min: ${price_range['min']:,.2f}")
        print(f"   Max: ${price_range['max']:,.2f}")
        print(f"   Avg: ${price_range['avg']:,.2f}")
        print(f"   Suppliers: {price_range['count']}")


def print_in_stock_list(limit: int = 10):
    """
    Print list of GPUs currently in stock.
    
    Args:
        limit: Number of results to show
    """
    print(f"\n📦 In-Stock GPUs (Top {limit})")
    print("=" * 80)
    print(f"{'GPU Model':<30} {'Price':<15} {'Lead Time':<15} {'Supplier':<20}")
    print("-" * 80)
    
    gpus = get_in_stock_gpus(limit)
    
    for gpu in gpus:
        model = gpu.get('gpu_model', 'Unknown')[:28]
        price = f"${gpu['price_usd']:,.2f}" if gpu.get('price_usd') else "N/A"
        lead_time = f"{gpu['lead_time_days']} days" if gpu.get('lead_time_days') else "N/A"
        supplier = gpu.get('supplier', 'Unknown')[:18]
        
        print(f"{model:<30} {price:<15} {lead_time:<15} {supplier:<20}")
    
    print("=" * 80)


def main():
    """Run supply monitoring examples."""
    print("=" * 80)
    print("GPU Supply Monitor")
    print("=" * 80)
    
    # Monitor specific GPU
    print_supply_status("NVIDIA A100 80GB")
    
    # Show in-stock GPUs
    print_in_stock_list(limit=10)
    
    # Monitor another GPU
    print_supply_status("NVIDIA H100")
    
    print("\n" + "=" * 80)
    print("✅ Monitoring complete!")
    print("=" * 80)
    print("\n💡 Tip: Run this script periodically to track GPU availability and pricing trends.")


if __name__ == "__main__":
    main()

