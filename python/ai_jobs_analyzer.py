"""
AI Jobs Market Analyzer
Analyze AI and ML job market trends, salaries, and opportunities.
"""

import requests
import os
from typing import Dict, Any, List
from collections import Counter


API_BASE_URL = "https://autonomous-alt-data-api-factory.p.rapidapi.com"
API_KEY = os.getenv("RAPIDAPI_KEY", "your-api-key-here")

HEADERS = {
    "X-RapidAPI-Key": API_KEY,
    "X-RapidAPI-Host": "autonomous-alt-data-api-factory.p.rapidapi.com"
}


def get_ai_jobs(
    company: str = None,
    location: str = None,
    experience_level: str = None,
    salary_min: int = None,
    limit: int = 100
) -> List[Dict[str, Any]]:
    """
    Get AI job postings with filters.
    
    Args:
        company: Company name filter
        location: Location filter
        experience_level: Experience level filter
        salary_min: Minimum salary filter
        limit: Maximum number of results
    
    Returns:
        List of job postings
    """
    url = f"{API_BASE_URL}/v1/ai-jobs"
    
    params = {"limit": limit}
    if company:
        params["company"] = company
    if location:
        params["location"] = location
    if experience_level:
        params["experience_level"] = experience_level
    if salary_min:
        params["salary_min"] = salary_min
    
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


def analyze_salary_trends(location: str = None, experience_level: str = None) -> Dict[str, Any]:
    """
    Analyze salary trends for AI jobs.
    
    Args:
        location: Location filter
        experience_level: Experience level filter
    
    Returns:
        Salary statistics
    """
    jobs = get_ai_jobs(location=location, experience_level=experience_level, limit=100)
    
    if not jobs:
        return {}
    
    salaries = []
    for job in jobs:
        if job.get('salary_min') and job.get('salary_max'):
            avg_salary = (job['salary_min'] + job['salary_max']) / 2
            salaries.append(avg_salary)
    
    if not salaries:
        return {}
    
    return {
        "count": len(salaries),
        "min": min(salaries),
        "max": max(salaries),
        "avg": sum(salaries) / len(salaries),
        "median": sorted(salaries)[len(salaries) // 2]
    }


def analyze_top_companies(limit: int = 100) -> List[tuple]:
    """
    Find top companies hiring AI talent.
    
    Args:
        limit: Maximum jobs to analyze
    
    Returns:
        List of (company, count) tuples sorted by count
    """
    jobs = get_ai_jobs(limit=limit)
    
    companies = [job.get('company', 'Unknown') for job in jobs]
    company_counts = Counter(companies)
    
    return company_counts.most_common(10)


def analyze_location_distribution(limit: int = 100) -> List[tuple]:
    """
    Analyze geographic distribution of AI jobs.
    
    Args:
        limit: Maximum jobs to analyze
    
    Returns:
        List of (location, count) tuples sorted by count
    """
    jobs = get_ai_jobs(limit=limit)
    
    locations = [job.get('location', 'Unknown') for job in jobs]
    location_counts = Counter(locations)
    
    return location_counts.most_common(10)


def print_market_analysis():
    """Print comprehensive AI job market analysis."""
    print("=" * 80)
    print("AI Jobs Market Analysis")
    print("=" * 80)
    
    # Overall salary trends
    print("\n💰 Salary Trends (Overall)")
    print("-" * 60)
    stats = analyze_salary_trends()
    if stats:
        print(f"Sample size: {stats['count']} jobs")
        print(f"Average salary: ${stats['avg']:,.2f}")
        print(f"Median salary: ${stats['median']:,.2f}")
        print(f"Range: ${stats['min']:,.2f} - ${stats['max']:,.2f}")
    
    # Senior level salaries
    print("\n💰 Salary Trends (Senior Level)")
    print("-" * 60)
    senior_stats = analyze_salary_trends(experience_level="senior")
    if senior_stats:
        print(f"Sample size: {senior_stats['count']} jobs")
        print(f"Average salary: ${senior_stats['avg']:,.2f}")
        print(f"Range: ${senior_stats['min']:,.2f} - ${senior_stats['max']:,.2f}")
    
    # Top companies
    print("\n🏢 Top Companies Hiring AI Talent")
    print("-" * 60)
    top_companies = analyze_top_companies()
    for i, (company, count) in enumerate(top_companies, 1):
        print(f"{i:2d}. {company:<30} {count:>3} jobs")
    
    # Location distribution
    print("\n📍 Top Locations for AI Jobs")
    print("-" * 60)
    top_locations = analyze_location_distribution()
    for i, (location, count) in enumerate(top_locations, 1):
        print(f"{i:2d}. {location:<40} {count:>3} jobs")
    
    print("\n" + "=" * 80)


def print_job_listings(location: str = None, experience_level: str = None, limit: int = 10):
    """
    Print formatted job listings.
    
    Args:
        location: Location filter
        experience_level: Experience level filter
        limit: Number of jobs to show
    """
    jobs = get_ai_jobs(location=location, experience_level=experience_level, limit=limit)
    
    if not jobs:
        print("❌ No jobs found")
        return
    
    print(f"\n💼 AI Job Listings (Top {len(jobs)})")
    print("=" * 80)
    
    for i, job in enumerate(jobs, 1):
        print(f"\n{i}. {job['job_title']} at {job['company']}")
        print(f"   Location: {job.get('location', 'N/A')}")
        if job.get('salary_min') and job.get('salary_max'):
            print(f"   Salary: ${job['salary_min']:,} - ${job['salary_max']:,}")
        print(f"   Type: {job.get('job_type', 'N/A')}")
        print(f"   Level: {job.get('experience_level', 'N/A')}")


def main():
    """Run job market analysis examples."""
    print("=" * 80)
    print("AI Jobs Market Analyzer")
    print("=" * 80)
    
    # Market analysis
    print_market_analysis()
    
    # Job listings - Senior level
    print("\n" + "=" * 80)
    print("Senior AI Jobs (High Salary)")
    print("=" * 80)
    print_job_listings(experience_level="senior", limit=10)
    
    print("\n" + "=" * 80)
    print("✅ Analysis complete!")
    print("=" * 80)


if __name__ == "__main__":
    main()

