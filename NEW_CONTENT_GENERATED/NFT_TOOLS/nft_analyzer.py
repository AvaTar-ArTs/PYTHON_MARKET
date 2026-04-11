#!/usr/bin/env python3
"""
NFT Collection Analyzer - Analyze NFT collection statistics
============================================================
Analyze trait distribution, rarity rankings, and collection metrics.

Features:
- Trait distribution analysis
- Rarity ranking
- Collection statistics
- Export reports

Usage:
    python nft_analyzer.py collection.json
    python nft_analyzer.py collection.json --report report.json
"""

import argparse
import json
from pathlib import Path
from typing import Dict, List
from collections import Counter

class NFTAnalyzer:
    """Analyze NFT collections."""
    
    def __init__(self, collection: List[Dict]):
        self.collection = collection
    
    def analyze_traits(self) -> Dict:
        """Analyze trait distribution."""
        trait_counts = {}
        
        for nft in self.collection:
            for attr in nft.get('attributes', []):
                trait_type = attr['trait_type']
                value = attr['value']
                
                if trait_type not in trait_counts:
                    trait_counts[trait_type] = Counter()
                trait_counts[trait_type][value] += 1
        
        # Convert to percentages
        trait_distribution = {}
        for trait_type, counts in trait_counts.items():
            total = sum(counts.values())
            trait_distribution[trait_type] = {
                value: {"count": count, "percentage": count / total * 100}
                for value, count in counts.most_common()
            }
        
        return trait_distribution
    
    def get_rarity_ranking(self) -> List[Dict]:
        """Get NFTs ranked by rarity."""
        return sorted(self.collection, key=lambda x: x.get('rarity_score', 0), reverse=True)
    
    def get_statistics(self) -> Dict:
        """Get collection statistics."""
        rarities = [nft.get('rarity_score', 0) for nft in self.collection]
        
        return {
            "total_nfts": len(self.collection),
            "rarity_stats": {
                "min": min(rarities) if rarities else 0,
                "max": max(rarities) if rarities else 0,
                "avg": sum(rarities) / len(rarities) if rarities else 0
            }
        }

def main():
    parser = argparse.ArgumentParser(description="NFT Collection Analyzer")
    parser.add_argument("collection", type=str, help="Collection JSON file")
    parser.add_argument("--report", type=str, help="Output report file")
    
    args = parser.parse_args()
    
    with open(args.collection) as f:
        collection = json.load(f)
    
    analyzer = NFTAnalyzer(collection)
    
    stats = analyzer.get_statistics()
    traits = analyzer.analyze_traits()
    ranking = analyzer.get_rarity_ranking()[:10]
    
    print(f"📊 Collection Statistics:")
    print(f"   Total NFTs: {stats['total_nfts']}")
    print(f"   Rarity Avg: {stats['rarity_stats']['avg']:.2f}")
    
    print(f"\n🏆 Top 10 Rarest:")
    for i, nft in enumerate(ranking, 1):
        print(f"   {i}. {nft['name']} - Score: {nft['rarity_score']:.2f}")
    
    if args.report:
        report = {
            "statistics": stats,
            "trait_distribution": traits,
            "top_10_rarest": ranking
        }
        with open(args.report, 'w') as f:
            json.dump(report, f, indent=2)
        print(f"\n✅ Report saved: {args.report}")

if __name__ == "__main__":
    main()
