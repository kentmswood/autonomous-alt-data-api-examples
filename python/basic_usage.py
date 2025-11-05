"""
Basic usage examples for Autonomous Alt-Data API Factory
This script demonstrates basic API calls for all three endpoints.
"""

import requests
import os
from typing import Optional, Dict, Any


# API Configuration
API_BASE_URL = "https://autonomous-alt-data-api-factory.p.rapidapi.com"
API_KEY = os.getenv("RAPIDAPI_KEY", "your-api-key-here")  # Set via environment variable or replace directly

HEADERS = {
    "X-RapidAPI-Key": API_KEY,
    "X-RapidAPI-Host": "autonomous-alt-data-api-factory.p.rapidapi.com"
}


def get_cloud_gpu_prices(
    provider: Optional[str] = None,
    region: Optional[str] = None,
    gpu_type: Optional[str] = None,
    limit: int = 10
) -> Optional[Dict[str, Any]]:
    """
    Get cloud GPU prices from major cloud providers.
    
    Args:
        provider: Cloud provider (AWS, Google Cloud, Azure, Oracle Cloud)
        region: Region filter
        gpu_type: GPU type (V100, A100, H100, T4, P100)
        limit: Maximum number of results
    
    Returns:
        API response data or None if error
    """
    url = f"{API_BASE_URL}/v1/cloud-gpu/prices"
    
    params = {"limit": limit}
    if provider:
        params["provider"] = provider
    if region:
        params["region"] = region
    if gpu_type:
        params["gpu_type"] = gpu_type
    
    try:
        response = requests.get(url, headers=HEADERS, params=params)
        response.raise_for_status()
        data = response.json()
        
        if data.get("success"):
            print(f"✅ Found {data['total']} GPU price records")
            for item in data["data"]:
                print(f"  {item['provider']} - {item['instance_type']}: "
                      f"${item['price_per_hour']}/hour ({item['gpu_type']}, {item['gpu_count']} GPUs)")
            return data
        else:
            print(f"❌ Request failed: {data.get('message', 'Unknown error')}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: {e}")
        return None


def get_gpu_supply(
    gpu_model: Optional[str] = None,
    availability: Optional[str] = None,
    supplier: Optional[str] = None,
    limit: int = 10
) -> Optional[Dict[str, Any]]:
    """
    Get GPU supply and availability information.
    
    Args:
        gpu_model: GPU model filter (e.g., "NVIDIA A100 80GB")
        availability: Availability status (in_stock, limited, out_of_stock, pre_order)
        supplier: Supplier filter
        limit: Maximum number of results
    
    Returns:
        API response data or None if error
    """
    url = f"{API_BASE_URL}/v1/gpu-supply"
    
    params = {"limit": limit}
    if gpu_model:
        params["gpu_model"] = gpu_model
    if availability:
        params["availability"] = availability
    if supplier:
        params["supplier"] = supplier
    
    try:
        response = requests.get(url, headers=HEADERS, params=params)
        response.raise_for_status()
        data = response.json()
        
        if data.get("success"):
            print(f"✅ Found {data['total']} GPU supply records")
            for item in data["data"]:
                print(f"  {item['gpu_model']}: {item['availability']}")
                if item.get('price_usd'):
                    print(f"    Price: ${item['price_usd']:,.2f}")
                if item.get('lead_time_days'):
                    print(f"    Lead time: {item['lead_time_days']} days")
            return data
        else:
            print(f"❌ Request failed: {data.get('message', 'Unknown error')}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: {e}")
        return None


def get_ai_jobs(
    company: Optional[str] = None,
    location: Optional[str] = None,
    job_type: Optional[str] = None,
    experience_level: Optional[str] = None,
    salary_min: Optional[int] = None,
    limit: int = 10
) -> Optional[Dict[str, Any]]:
    """
    Get AI and machine learning job postings.
    
    Args:
        company: Company name filter
        location: Location filter
        job_type: Job type (full_time, part_time, contract)
        experience_level: Experience level (entry, mid, senior, executive)
        salary_min: Minimum salary in USD
        limit: Maximum number of results
    
    Returns:
        API response data or None if error
    """
    url = f"{API_BASE_URL}/v1/ai-jobs"
    
    params = {"limit": limit}
    if company:
        params["company"] = company
    if location:
        params["location"] = location
    if job_type:
        params["job_type"] = job_type
    if experience_level:
        params["experience_level"] = experience_level
    if salary_min:
        params["salary_min"] = salary_min
    
    try:
        response = requests.get(url, headers=HEADERS, params=params)
        response.raise_for_status()
        data = response.json()
        
        if data.get("success"):
            print(f"✅ Found {data['total']} AI job postings")
            for job in data["data"]:
                print(f"  {job['company']} - {job['job_title']}")
                print(f"    Location: {job['location']}")
                if job.get('salary_min') and job.get('salary_max'):
                    print(f"    Salary: ${job['salary_min']:,} - ${job['salary_max']:,}")
            return data
        else:
            print(f"❌ Request failed: {data.get('message', 'Unknown error')}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: {e}")
        return None


def main():
    """Run example API calls."""
    print("=" * 60)
    print("Autonomous Alt-Data API Factory - Basic Usage Examples")
    print("=" * 60)
    print()
    
    # Example 1: Get AWS GPU prices
    print("📊 Example 1: Get AWS GPU Prices")
    print("-" * 60)
    get_cloud_gpu_prices(provider="AWS", limit=5)
    print()
    
    # Example 2: Get A100 GPU prices from all providers
    print("📊 Example 2: Get A100 GPU Prices from All Providers")
    print("-" * 60)
    get_cloud_gpu_prices(gpu_type="A100", limit=10)
    print()
    
    # Example 3: Check GPU supply
    print("📦 Example 3: Check GPU Supply")
    print("-" * 60)
    get_gpu_supply(availability="in_stock", limit=5)
    print()
    
    # Example 4: Get AI jobs
    print("💼 Example 4: Get AI Jobs (Senior Level)")
    print("-" * 60)
    get_ai_jobs(experience_level="senior", salary_min=150000, limit=5)
    print()
    
    print("=" * 60)
    print("✅ Examples completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()

