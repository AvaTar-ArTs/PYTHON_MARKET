#!/usr/bin/env python3
# elasticsearch-setup-improved/scripts/demo_autotag_search.py

import os
import sys
import requests
import json
from pathlib import Path

ES_URL = "http://localhost:9200"
INDEX_NAME = "documents"

def demo_search_examples():
    """Demonstrate various search capabilities of the enhanced system"""
    
    print("🔍 Enhanced Elasticsearch Search Demo with AutoTagger Integration")
    print("=" * 65)
    
    # Example 1: Business value prioritized search
    print("\n1. Searching for 'AI automation' (business value prioritized):")
    search_body = {
        "query": {
            "multi_match": {
                "query": "AI automation",
                "fields": ["content", "title", "tags^2", "category^3"]
            }
        },
        "_source": ["title", "file_path", "category", "business_value", "tags"],
        "size": 5,
        "sort": [
            {"business_value": {"order": "desc"}},
            {"_score": {"order": "desc"}}
        ]
    }
    
    response = requests.post(f"{ES_URL}/{INDEX_NAME}/_search", 
                            json=search_body,
                            headers={"Content-Type": "application/json"})
    
    if response.status_code == 200:
        results = response.json()
        hits = results.get('hits', {}).get('hits', [])
        for i, hit in enumerate(hits[:3], 1):
            source = hit['_source']
            print(f"   {i}. {source.get('title', 'N/A')} (Biz Value: {source.get('business_value', 0):.2f})")
            print(f"      Category: {source.get('category', 'N/A')}")
            print(f"      Tags: {', '.join(source.get('tags', [])[:3])}")
    else:
        print(f"   Search failed: {response.text}")
    
    # Example 2: Category-filtered search
    print("\n2. Searching for 'python' in Data Analysis category:")
    search_body = {
        "query": {
            "bool": {
                "must": [
                    {
                        "multi_match": {
                            "query": "python",
                            "fields": ["content", "title", "tags"]
                        }
                    },
                    {
                        "term": {"category.keyword": "Data Analysis"}
                    }
                ]
            }
        },
        "_source": ["title", "file_path", "category", "complexity"],
        "size": 5
    }
    
    response = requests.post(f"{ES_URL}/{INDEX_NAME}/_search", 
                            json=search_body,
                            headers={"Content-Type": "application/json"})
    
    if response.status_code == 200:
        results = response.json()
        hits = results.get('hits', {}).get('hits', [])
        for i, hit in enumerate(hits[:3], 1):
            source = hit['_source']
            print(f"   {i}. {source.get('title', 'N/A')} (Complexity: {source.get('complexity', 'N/A')})")
    else:
        print(f"   Search failed: {response.text}")
    
    # Example 3: Semantic score search
    print("\n3. Searching for 'machine learning' with semantic scoring:")
    search_body = {
        "query": {
            "bool": {
                "should": [
                    {
                        "multi_match": {
                            "query": "machine learning",
                            "fields": ["content", "title", "tags"]
                        }
                    }
                ],
                "filter": [
                    {
                        "range": {
                            "semantic_scores.AI/ML": {"gte": 5.0}
                        }
                    }
                ]
            }
        },
        "_source": ["title", "file_path", "category", "semantic_scores"],
        "size": 5,
        "sort": [{"semantic_scores.AI/ML": {"order": "desc"}}]
    }
    
    response = requests.post(f"{ES_URL}/{INDEX_NAME}/_search", 
                            json=search_body,
                            headers={"Content-Type": "application/json"})
    
    if response.status_code == 200:
        results = response.json()
        hits = results.get('hits', {}).get('hits', [])
        for i, hit in enumerate(hits[:3], 1):
            source = hit['_source']
            ml_score = source.get('semantic_scores', {}).get('AI/ML', 0)
            print(f"   {i}. {source.get('title', 'N/A')} (ML Score: {ml_score})")
    else:
        print(f"   Search failed: {response.text}")

def check_index_status():
    """Check if the documents index exists and has data"""
    try:
        response = requests.get(f"{ES_URL}/{INDEX_NAME}")
        if response.status_code == 200:
            print("\n✅ Documents index exists")
            
            # Check document count
            count_response = requests.get(f"{ES_URL}/{INDEX_NAME}/_count")
            if count_response.status_code == 200:
                count_data = count_response.json()
                doc_count = count_data.get('count', 0)
                print(f"📊 Index contains {doc_count} documents")
                
                if doc_count > 0:
                    # Show sample document structure
                    sample_response = requests.get(f"{ES_URL}/{INDEX_NAME}/_search", 
                                                 params={"size": 1})
                    if sample_response.status_code == 200:
                        sample_data = sample_response.json()
                        hits = sample_data.get('hits', {}).get('hits', [])
                        if hits:
                            source = hits[0]['_source']
                            print(f"📋 Sample document fields: {list(source.keys())}")
        else:
            print("\n❌ Documents index does not exist")
            print("   Run 'python index_documents_with_autotag.py' to create and populate the index")
    except Exception as e:
        print(f"\n❌ Could not connect to Elasticsearch: {str(e)}")
        print("   Make sure Elasticsearch is running with 'docker-compose up -d'")

if __name__ == "__main__":
    print("Checking Elasticsearch connection...")
    
    # Check if Elasticsearch is running
    try:
        health_response = requests.get(f"{ES_URL}/_cluster/health")
        if health_response.status_code == 200:
            print("✅ Elasticsearch cluster is healthy")
        else:
            print("❌ Elasticsearch is not responding")
            sys.exit(1)
    except Exception as e:
        print(f"❌ Could not connect to Elasticsearch: {str(e)}")
        print("   Make sure you've started the services with 'docker-compose up -d'")
        sys.exit(1)
    
    check_index_status()
    demo_search_examples()
    
    print("\n💡 Tips for using the enhanced system:")
    print("   - Use business_value field to prioritize important documents")
    print("   - Filter by category to narrow down results")
    print("   - Leverage semantic_scores for topic-specific searches")
    print("   - Access Kibana at http://localhost:5601 for visual analytics")