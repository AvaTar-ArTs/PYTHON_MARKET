#!/usr/bin/env python3
"""
NFT Collection Generator - Procedural NFT Art Generation
=========================================================
Generate unique NFT collections with configurable traits and rarity.

Features:
- Trait-based generation
- Rarity configuration
- Metadata JSON creation
- Image composition
- Collection statistics

Usage:
    python nft_generator.py --config traits.json --count 1000 --output collection/
"""

import argparse
import json
import random
from pathlib import Path
from typing import Dict, List


class NFTGenerator:
    """Generate NFT collections with traits."""

    def __init__(self, config: Dict):
        self.config = config
        self.traits = config.get("traits", {})
        self.collection_size = config.get("collection_size", 1000)

    def generate_collection(self) -> List[Dict]:
        """Generate entire NFT collection."""
        collection = []

        for i in range(self.collection_size):
            nft = {
                "id": i,
                "name": f"{self.config.get('name', 'Collection')} #{i}",
                "attributes": self._generate_traits(),
                "rarity_score": 0,
            }
            nft["rarity_score"] = self._calculate_rarity(nft["attributes"])
            collection.append(nft)

        return collection

    def _generate_traits(self) -> List[Dict]:
        """Generate random traits based on configuration."""
        traits = []
        for trait_type, options in self.traits.items():
            selected = random.choices(
                options["values"], weights=options.get("weights", None), k=1
            )[0]
            traits.append({"trait_type": trait_type, "value": selected})
        return traits

    def _calculate_rarity(self, traits: List[Dict]) -> float:
        """Calculate NFT rarity score."""
        score = 0
        for trait in traits:
            trait_type = trait["trait_type"]
            value = trait["value"]

            if trait_type in self.traits:
                options = self.traits[trait_type]["values"]
                weights = self.traits[trait_type].get("weights", [1] * len(options))
                total_weight = sum(weights)
                idx = options.index(value)
                probability = weights[idx] / total_weight
                score += 1 / probability

        return round(score, 2)


def main():
    parser = argparse.ArgumentParser(description="NFT Collection Generator")
    parser.add_argument(
        "--config", type=str, default="traits.json", help="Traits config file"
    )
    parser.add_argument("--count", type=int, default=1000, help="Collection size")
    parser.add_argument(
        "--output", type=str, default="collection.json", help="Output file"
    )

    args = parser.parse_args()

    # Load or create default config
    config_path = Path(args.config)
    if config_path.exists():
        with open(config_path) as f:
            config = json.load(f)
    else:
        config = {
            "name": "My NFT Collection",
            "collection_size": args.count,
            "traits": {
                "Background": {
                    "values": ["Blue", "Red", "Green", "Purple"],
                    "weights": [40, 30, 20, 10],
                },
                "Body": {
                    "values": ["Human", "Robot", "Alien", "Zombie"],
                    "weights": [50, 25, 15, 10],
                },
                "Eyes": {
                    "values": ["Normal", "Laser", "3D", "Closed"],
                    "weights": [60, 20, 15, 5],
                },
                "Mouth": {
                    "values": ["Smile", "Frown", "Open", "Mask"],
                    "weights": [40, 30, 20, 10],
                },
            },
        }
        with open(config_path, "w") as f:
            json.dump(config, f, indent=2)

    config["collection_size"] = args.count
    generator = NFTGenerator(config)
    collection = generator.generate_collection()

    output_path = Path(args.output)
    with open(output_path, "w") as f:
        json.dump(collection, f, indent=2)

    print(f"✅ Generated {len(collection)} NFTs -> {output_path}")

    # Show rarity distribution
    rarities = [nft["rarity_score"] for nft in collection]
    print("📊 Rarity Stats:")
    print(f"   Min: {min(rarities):.2f}")
    print(f"   Max: {max(rarities):.2f}")
    print(f"   Avg: {sum(rarities)/len(rarities):.2f}")


if __name__ == "__main__":
    main()
