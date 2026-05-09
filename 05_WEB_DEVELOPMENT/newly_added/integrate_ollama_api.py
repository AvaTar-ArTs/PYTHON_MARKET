#!/usr/bin/env python3
"""
Ollama API Integration for Enhanced Clipboard Tagger
Connects the clipboard tagger with local Ollama models for advanced analysis
"""

import os
import json
import requests
from pathlib import Path
from typing import Dict, Optional, List
import sqlite3
from datetime import datetime


class OllamaClipboardAnalyzer:
    """Integrates Ollama API with clipboard content analysis"""

    def __init__(self, ollama_host: str = None, model: str = None):
        self.ollama_host = ollama_host or os.getenv(
            "PASTE_OLLAMA_HOST", "http://localhost:11434"
        )
        self.model = model or os.getenv("PASTE_OLLAMA_MODEL", "llama3.1:latest")

    def test_connection(self) -> bool:
        """Test connection to Ollama server"""
        try:
            response = requests.get(f"{self.ollama_host}/api/tags", timeout=5)
            return response.status_code == 200
        except:
            return False

    def analyze_content(self, content: str, category: str) -> Dict:
        """Analyze clipboard content using Ollama"""
        if not content.strip():
            return {}

        # Limit content length to prevent token overflow
        truncated_content = content[:2000] if len(content) > 2000 else content

        prompt = f"""
        Analyze this clipboard content and provide structured insights:

        Content: {truncated_content}
        Current Category: {category}

        Provide your analysis in the following JSON format:
        {{
            "refined_category": "More specific category based on content",
            "content_type": "Specific type (code, command, text, data, etc.)",
            "business_value": "Numerical score 1-10 for business importance",
            "sensitivity_level": "Numerical score 1-10 for sensitivity",
            "actionability": "Numerical score 1-10 for how actionable this is",
            "summary": "Brief 1-sentence summary",
            "keywords": ["list", "of", "relevant", "keywords"],
            "potential_use": "How this content might be useful"
        }}

        Be precise and concise in your analysis.
        """

        try:
            response = requests.post(
                f"{self.ollama_host}/api/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {"temperature": 0.1, "top_p": 0.9},
                },
                timeout=30,
            )

            if response.status_code == 200:
                result = response.json()
                # Extract the response text and try to parse as JSON
                response_text = result.get("response", "")

                # Try to find JSON in the response
                start_idx = response_text.find("{")
                end_idx = response_text.rfind("}") + 1

                if start_idx != -1 and end_idx != 0:
                    json_str = response_text[start_idx:end_idx]
                    try:
                        ai_analysis = json.loads(json_str)
                        return ai_analysis
                    except json.JSONDecodeError:
                        # If JSON parsing fails, return basic info
                        return {
                            "ai_analysis_error": "Could not parse AI response as JSON",
                            "raw_response": response_text,
                        }
                else:
                    return {
                        "ai_analysis_error": "Could not find JSON in AI response",
                        "raw_response": response_text,
                    }
            else:
                return {
                    "ai_analysis_error": f"Ollama API error: {response.status_code}",
                    "error_details": response.text,
                }

        except requests.exceptions.RequestException as e:
            return {"ai_analysis_error": f"Connection error: {str(e)}"}
        except Exception as e:
            return {"ai_analysis_error": f"Unexpected error: {str(e)}"}


class EnhancedClipboardTaggerWithAPI:
    """Enhanced version of clipboard tagger with API integration"""

    def __init__(self, db_path: str = None, output_dir: str = None):
        self.db_path = Path(db_path) if db_path else self._get_default_db_path()
        self.output_dir = (
            Path(output_dir)
            if output_dir
            else Path.home() / "Documents" / "enhanced-clipboard-api-tagged"
        )
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # Initialize Ollama analyzer
        self.ollama_analyzer = OllamaClipboardAnalyzer()

        # Semantic categories for basic classification
        self.semantic_categories = {
            "Code Snippets": {
                "keywords": {
                    "def ": 10,
                    "function": 10,
                    "class ": 9,
                    "import": 8,
                    "from": 8,
                    "if __name__": 9,
                    "async": 7,
                    "await": 7,
                    "lambda": 6,
                    "console.log": 8,
                    "document.": 7,
                    "window.": 7,
                    "SELECT ": 8,
                    "INSERT ": 8,
                    "UPDATE ": 8,
                    "DELETE ": 8,
                    "CREATE ": 7,
                    "ALTER ": 7,
                    "DROP ": 7,
                },
                "patterns": [
                    r"def\s+\w+\s*\(",  # Python function definitions
                    r"function\s+\w+\s*\(",  # JS function definitions
                    r"class\s+\w+",  # Class definitions
                    r"import\s+\w+",  # Import statements
                    r"SELECT\s+.+\s+FROM",  # SQL queries
                    r"\{[^}}]*\}",  # JSON-like structures
                    r"\[[^\]]*\]",  # Array-like structures
                ],
            },
            "System Commands": {
                "keywords": {
                    "cd ": 8,
                    "ls ": 7,
                    "mkdir ": 7,
                    "rm ": 7,
                    "cp ": 7,
                    "mv ": 7,
                    "git ": 9,
                    "npm ": 8,
                    "yarn ": 8,
                    "docker": 8,
                    "kubectl": 9,
                    "python": 8,
                    "pip": 7,
                    "brew": 7,
                    "curl": 7,
                    "wget": 7,
                },
                "patterns": [
                    r"^\s*(cd|ls|pwd|mkdir|rm|cp|mv|git|npm|yarn|docker|python|pip|brew|curl|wget)\s+",
                ],
            },
            "URLs & Links": {
                "keywords": {
                    "http://": 10,
                    "https://": 10,
                    "www.": 8,
                    ".com": 6,
                    ".org": 6,
                    ".net": 6,
                    ".edu": 6,
                    ".gov": 6,
                    "github.com": 9,
                    "stackoverflow.com": 9,
                },
                "patterns": [
                    r'https?://[^\s<>"{}|\\^`\[\]]+',
                    r'www\.[^\s<>"{}|\\^`\[\]]+',
                    r'[a-zA-Z0-9.-]+\.(com|org|net|edu|gov|io|ai)[^\s<>"{}|\\^`\[\]]*',
                ],
            },
            "Business Content": {
                "keywords": {
                    "revenue": 9,
                    "profit": 9,
                    "sales": 8,
                    "marketing": 8,
                    "customer": 7,
                    "product": 7,
                    "service": 7,
                    "strategy": 8,
                    "growth": 8,
                    "ROI": 9,
                    "KPI": 8,
                    "dashboard": 7,
                    "analytics": 8,
                    "report": 6,
                }
            },
            "Contact Information": {
                "keywords": {
                    "@": 8,
                    "email": 7,
                    "gmail": 8,
                    "yahoo": 7,
                    "hotmail": 7,
                    "phone": 7,
                    "tel:": 8,
                    "+1-": 6,
                    "(555)": 6,
                },
                "patterns": [
                    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b",  # Email
                    r"\b\d{3}[-.]?\d{3}[-.]?\d{4}\b",  # Phone numbers
                    r"\+1[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}",  # International format
                ],
            },
            "Financial Data": {
                "keywords": {
                    "$": 6,
                    "€": 6,
                    "£": 6,
                    "¥": 6,
                    "USD": 7,
                    "EUR": 7,
                    "GBP": 7,
                    "balance": 7,
                    "account": 7,
                    "transaction": 8,
                    "payment": 7,
                    "invoice": 7,
                    "receipt": 6,
                    "budget": 7,
                },
                "patterns": [
                    r"\$\d+(?:,\d{{3}})*(?:\.\d{{2}})?",  # Currency amounts
                    r"\b\d{{1,2}}/\d{{1,2}}/\d{{4}}\b",  # Dates
                ],
            },
        }

    def _get_default_db_path(self) -> Path:
        """Get the default Paste.app database path"""
        return (
            Path.home()
            / "Library"
            / "Application Support"
            / "com.wiheads.paste-setapp"
            / "db.sqlite"
        )

    def convert_coredata_timestamp(self, ts: float) -> Optional[datetime]:
        """Convert Core Data timestamp to datetime object"""
        if ts is None:
            return None
        # Core Data epoch is 2001-01-01 00:00:00 UTC (978307200 seconds after Unix epoch)
        return datetime.fromtimestamp(ts + 978307200)

    def categorize_content(self, content: str) -> tuple:
        """Basic categorization of content"""
        if not content:
            return "Empty Content", 0.0, {}

        # Handle non-string content
        if isinstance(content, list):
            content = " ".join(str(item) for item in content)
        elif not isinstance(content, str):
            content = str(content)

        content_lower = content.lower()
        scores = {}

        # Score against each category
        for category, config in self.semantic_categories.items():
            score = 0

            # Keyword scoring
            if "keywords" in config:
                for keyword, weight in config["keywords"].items():
                    if keyword.lower() in content_lower:
                        count = content_lower.count(keyword.lower())
                        score += count * weight

            # Pattern scoring
            if "patterns" in config:
                for pattern in config["patterns"]:
                    import re

                    matches = re.findall(pattern, content, re.IGNORECASE)
                    score += len(matches) * 5  # 5 points per pattern match

            scores[category] = score

        # Find highest scoring category
        if scores:
            best_category = max(scores.items(), key=lambda x: x[1])
            category_name, score = best_category

            # Calculate confidence
            confidence = min(score / (len(content) / 10 + 1), 1.0)  # Cap at 1.0

            # Generate basic metadata
            metadata = {
                "primary_keywords": self._extract_primary_keywords(content_lower),
                "content_length": len(content),
                "has_urls": bool(re.search(r"https?://|www\.", content)),
                "has_emails": bool(
                    re.search(
                        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b", content
                    )
                ),
                "has_code": "def " in content_lower
                or "function" in content_lower
                or "class " in content_lower,
                "has_commands": any(
                    cmd in content_lower
                    for cmd in ["cd ", "ls ", "mkdir ", "git ", "npm ", "docker"]
                ),
                "has_numbers": bool(re.search(r"\d", content)),
            }

            return category_name, min(confidence, 1.0), metadata

        return "Uncategorized", 0.0, {}

    def _extract_primary_keywords(self, content: str) -> List[str]:
        """Extract primary keywords from content"""
        import re

        # Remove common stop words and extract meaningful keywords
        stop_words = {
            "the",
            "a",
            "an",
            "and",
            "or",
            "but",
            "in",
            "on",
            "at",
            "to",
            "for",
            "of",
            "with",
            "by",
            "is",
            "are",
            "was",
            "were",
            "be",
            "been",
            "being",
            "have",
            "has",
            "had",
            "do",
            "does",
            "did",
            "will",
            "would",
            "could",
            "should",
            "may",
            "might",
            "must",
            "can",
            "this",
            "that",
            "these",
            "those",
            "i",
            "you",
            "he",
            "she",
            "it",
            "we",
            "they",
            "me",
            "him",
            "her",
            "us",
            "them",
            "my",
            "your",
            "his",
            "its",
            "our",
            "their",
            "mine",
            "yours",
            "ours",
            "theirs",
        }

        # Extract words and filter
        words = re.findall(r"\b[a-zA-Z]{4,}\b", content)  # Only words with 4+ chars
        keywords = [
            word
            for word in words
            if word.lower() not in stop_words and len(set(word)) > 2
        ]  # Remove repetitive chars

        # Return top 5 most frequent unique keywords
        from collections import Counter

        word_freq = Counter(keywords)
        return [word for word, freq in word_freq.most_common(5)]

    def predict_business_value(
        self, content: str, category: str, metadata: Dict
    ) -> float:
        """Predict business value of content (0-10 scale)"""
        value = 0.0

        # Handle non-string content
        if isinstance(content, list):
            content = " ".join(str(item) for item in content)
        elif not isinstance(content, str):
            content = str(content)

        # Category-based value
        category_values = {
            "Business Content": 8.0,
            "Code Snippets": 7.0,
            "System Commands": 6.0,
            "URLs & Links": 4.0,
            "Contact Information": 5.0,
            "Financial Data": 9.0,
            "Personal Notes": 3.0,
        }
        value += category_values.get(category, 3.0)

        # Content-based value indicators
        business_keywords = [
            "revenue",
            "profit",
            "sales",
            "growth",
            "ROI",
            "KPI",
            "dashboard",
            "analytics",
            "strategy",
            "investment",
            "market",
            "customer",
            "product",
            "service",
            "contract",
            "agreement",
            "proposal",
            "budget",
            "forecast",
        ]

        content_lower = content.lower()
        for keyword in business_keywords:
            if keyword in content_lower:
                value += 1.0

        # Code quality indicators
        if metadata.get("has_code", False):
            value += 1.0
            # Bonus for longer code snippets
            if metadata.get("content_length", 0) > 100:
                value += min(metadata["content_length"] / 500, 2.0)

        # URL quality indicators
        if metadata.get("has_urls", False):
            # Bonus for business-related domains
            if any(
                domain in content_lower
                for domain in ["linkedin.com", "github.com", "stackoverflow.com"]
            ):
                value += 1.0

        # Financial indicators
        if "financial" in category.lower() or metadata.get("has_numbers", False):
            value += 1.0

        return min(value, 10.0)  # Cap at 10

    def extract_content_from_preview(self, preview_blob: bytes) -> Optional[str]:
        """Extract text content from Paste.app's ZRAWPREVIEW field"""
        if not preview_blob:
            return None

        try:
            # Parse the JSON data from the blob
            data = json.loads(preview_blob.decode("utf-8"))

            # Check if it's a text-type entry and extract the content
            if isinstance(data, dict):
                if data.get("type") == "text" and "text" in data:
                    return data["text"]
                elif "content" in data:
                    return data["content"]
                elif "value" in data:
                    return data["value"]

            # If it's a list of items, try to extract text from the first text item
            elif isinstance(data, list):
                for item in data:
                    if isinstance(item, dict):
                        if item.get("type") == "text" and "text" in item:
                            return item["text"]
                        elif "content" in item:
                            return item["content"]

            return None

        except (json.JSONDecodeError, UnicodeDecodeError, AttributeError):
            # Return None if parsing fails for any reason
            return None

    def process_clipboard_history_with_api(self, limit: int = None) -> List[Dict]:
        """Process clipboard history with both basic and API-enhanced analysis"""
        print("🔄 PROCESSING CLIPBOARD HISTORY WITH OLLAMA INTEGRATION")
        print("=" * 70)

        # Test Ollama connection
        if self.ollama_analyzer.test_connection():
            print("✅ Ollama connection successful")
            use_ollama = True
        else:
            print("⚠️ Ollama server not accessible, using basic analysis only")
            use_ollama = False

        # Validate database exists
        if not self.db_path.exists():
            print(f"❌ ERROR: Database not found: {self.db_path}")
            return []

        # Connect to database
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()

        # Get database size
        db_size = self.db_path.stat().st_size / (1024**3)  # Convert to GB
        print(f"Database: {self.db_path.name}")
        print(f"Size: {db_size:.2f} GB")

        # Query clipboard items
        query = """
        SELECT
            Z_PK,
            ZTITLE,
            ZCREATEDAT,
            ZTIMESTAMP,
            ZIDENTIFIER,
            ZCHECKSUM,
            ZRAWTYPE,
            ZRAWPREVIEW,
            length(ZRAWPREVIEW) as preview_size
        FROM ZITEMENTITY
        ORDER BY ZCREATEDAT DESC
        """

        if limit:
            query += f" LIMIT {limit}"

        cursor.execute(query)
        items = cursor.fetchall()

        print(f"Total items to process: {len(items):,}")
        print()

        processed_items = []

        for i, item in enumerate(items):
            (
                pk,
                title,
                created_ts,
                timestamp_ts,
                identifier,
                checksum,
                raw_type,
                raw_preview,
                preview_size,
            ) = item

            # Convert timestamp
            created_dt = self.convert_coredata_timestamp(created_ts)
            if not created_dt:
                continue

            # Extract content from preview if available
            content = None
            if raw_preview:
                content = self.extract_content_from_preview(raw_preview)

            # Basic categorization
            category, confidence, metadata = self.categorize_content(
                content or title or ""
            )

            # Predict business value
            business_value = self.predict_business_value(
                content or "", category, metadata
            )

            # Enhanced analysis with Ollama if available
            ai_analysis = {}
            if use_ollama and content and len(content.strip()) > 10:
                ai_analysis = self.ollama_analyzer.analyze_content(content, category)

            # Create processed item
            processed_item = {
                "id": pk,
                "title": title or "(no title)",
                "created": created_dt,
                "type": raw_type,
                "preview_size": preview_size,
                "content": content,
                "category": category,
                "confidence": confidence,
                "business_value": business_value,
                "metadata": metadata,
                "ai_analysis": ai_analysis,
            }

            processed_items.append(processed_item)

            # Progress indicator
            if (i + 1) % 50 == 0:
                print(f"   ✅ Processed {i+1:,} items with API integration...")

        conn.close()

        print("\n📊 ANALYSIS SUMMARY:")
        print(f"   Total items processed: {len(processed_items):,}")
        print(
            f"   Items with AI analysis: {sum(1 for item in processed_items if item['ai_analysis'])}"
        )

        return processed_items


def main():
    """Main function to run the API-integrated clipboard tagger"""
    import argparse

    parser = argparse.ArgumentParser(
        description="Enhanced Clipboard Tagger with Ollama API Integration"
    )
    parser.add_argument("--db-path", help="Path to Paste.app database")
    parser.add_argument("--output-dir", help="Output directory for results")
    parser.add_argument("--limit", type=int, help="Limit number of items to process")
    parser.add_argument(
        "--ollama-host",
        help="Ollama API host (default: from env or http://localhost:11434)",
    )
    parser.add_argument(
        "--ollama-model",
        help="Ollama model to use (default: from env or llama3.1:latest)",
    )

    args = parser.parse_args()

    # Initialize tagger with API integration
    tagger = EnhancedClipboardTaggerWithAPI(
        db_path=args.db_path, output_dir=args.output_dir
    )

    # Set Ollama configuration if provided
    if args.ollama_host:
        tagger.ollama_analyzer.ollama_host = args.ollama_host
    if args.ollama_model:
        tagger.ollama_analyzer.model = args.ollama_model

    # Process clipboard history with API integration
    items = tagger.process_clipboard_history_with_api(limit=args.limit)

    if items:
        print(
            f"\n✅ Processing complete! Enhanced analysis available for {len([i for i in items if i['ai_analysis']])} items."
        )
    else:
        print("❌ No items processed - check database path")


if __name__ == "__main__":
    main()
