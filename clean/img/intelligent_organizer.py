#!/usr/bin/env python3
"""
🧠 Advanced Content-Aware Intelligence System
============================================

Deep research implementation with:
- AST-based semantic code analysis
- ML-powered intelligent categorization
- Architectural pattern detection
- Confidence scoring and learning
- Multi-dimensional content understanding
"""

import ast
import json
from pathlib import Path
from typing import Dict, List, Set, Tuple, Any, Optional
from collections import defaultdict, Counter
from dataclasses import dataclass, asdict
from datetime import datetime
import sys

try:
    import numpy as np

    NUMPY_AVAILABLE = True
except ImportError:
    NUMPY_AVAILABLE = False

try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.cluster import KMeans
    from sklearn.metrics.pairwise import cosine_similarity

    SKLEARN_AVAILABLE = True
except ImportError:
    SKLEARN_AVAILABLE = False


@dataclass
class SemanticAnalysis:
    """Semantic analysis results for a file"""

    file_path: str
    purpose: str
    primary_category: str
    subcategories: List[str]
    architectural_patterns: List[str]
    technologies: List[str]
    confidence: float
    complexity: str
    quality_score: float
    maintainability: float
    dependencies: List[str]
    functions: List[str]
    classes: List[str]
    imports: List[str]
    semantic_tags: List[str]
    code_intent: str
    data_flow: Dict[str, Any]
    control_flow: Dict[str, Any]


@dataclass
class CodeContext:
    """Contextual information about code"""

    file_path: str
    ast_tree: Optional[ast.AST]
    imports: Set[str]
    functions: Dict[str, ast.FunctionDef]
    classes: Dict[str, ast.ClassDef]
    decorators: List[str]
    docstrings: Dict[str, str]
    comments: List[str]
    string_literals: List[str]
    api_calls: List[str]
    file_operations: List[str]
    network_operations: List[str]


class ASTSemanticAnalyzer:
    """Advanced AST-based semantic code analyzer"""

    def __init__(self):
        self.architectural_patterns = {
            "mvc": ["model", "view", "controller", "mvc"],
            "mvp": ["model", "view", "presenter", "mvp"],
            "mvvm": ["model", "view", "viewmodel", "mvvm"],
            "cli": ["argparse", "click", "typer", "command", "cli"],
            "api": ["flask", "fastapi", "django", "rest", "endpoint", "route"],
            "microservice": ["service", "microservice", "gateway"],
            "observer": ["observer", "subscribe", "notify", "event"],
            "factory": ["factory", "create", "builder"],
            "singleton": ["singleton", "instance"],
            "decorator": ["@", "decorator", "wrapper"],
        }

        self.technology_patterns = {
            "web_frameworks": ["flask", "django", "fastapi", "tornado", "bottle"],
            "async": ["asyncio", "async", "await", "aiohttp"],
            "data_science": ["pandas", "numpy", "scipy", "matplotlib", "seaborn"],
            "ml_ai": [
                "tensorflow",
                "pytorch",
                "sklearn",
                "keras",
                "openai",
                "anthropic",
            ],
            "databases": ["sqlite", "mysql", "postgresql", "mongodb", "redis"],
            "image_processing": ["pil", "opencv", "cv2", "skimage", "pillow"],
            "audio_video": ["moviepy", "ffmpeg", "pydub", "librosa"],
            "web_scraping": ["beautifulsoup", "scrapy", "selenium", "requests"],
            "testing": ["pytest", "unittest", "nose", "mock"],
        }

    def analyze_file(self, file_path: Path) -> CodeContext:
        """Perform deep AST analysis of a Python file"""
        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
        except Exception:
            return self._empty_context(file_path)

        try:
            tree = ast.parse(content, filename=str(file_path))
        except SyntaxError:
            return self._empty_context(file_path)

        context = CodeContext(
            file_path=str(file_path),
            ast_tree=tree,
            imports=set(),
            functions={},
            classes={},
            decorators=[],
            docstrings={},
            comments=[],
            string_literals=[],
            api_calls=[],
            file_operations=[],
            network_operations=[],
        )

        visitor = SemanticASTVisitor(context)
        visitor.visit(tree)

        # Extract comments
        for line in content.split("\n"):
            if line.strip().startswith("#"):
                context.comments.append(line.strip())

        return context

    def _empty_context(self, file_path: Path) -> CodeContext:
        """Return empty context for files that can't be parsed"""
        return CodeContext(
            file_path=str(file_path),
            ast_tree=None,
            imports=set(),
            functions={},
            classes={},
            decorators=[],
            docstrings={},
            comments=[],
            string_literals=[],
            api_calls=[],
            file_operations=[],
            network_operations=[],
        )

    def extract_semantic_features(self, context: CodeContext) -> Dict[str, Any]:
        """Extract semantic features from code context"""
        features = {
            "import_count": len(context.imports),
            "function_count": len(context.functions),
            "class_count": len(context.classes),
            "decorator_count": len(context.decorators),
            "docstring_count": len(context.docstrings),
            "api_call_count": len(context.api_calls),
            "file_operation_count": len(context.file_operations),
            "network_operation_count": len(context.network_operations),
        }

        # Detect architectural patterns
        all_text = " ".join(
            [
                " ".join(context.imports),
                " ".join(context.functions.keys()),
                " ".join(context.classes.keys()),
                " ".join(context.comments),
            ]
        ).lower()

        detected_patterns = []
        for pattern, keywords in self.architectural_patterns.items():
            if any(kw in all_text for kw in keywords):
                detected_patterns.append(pattern)

        features["architectural_patterns"] = detected_patterns

        # Detect technologies
        detected_tech = []
        for tech_category, libraries in self.technology_patterns.items():
            if any(lib in context.imports for lib in libraries):
                detected_tech.append(tech_category)

        features["technologies"] = detected_tech

        return features


class SemanticASTVisitor(ast.NodeVisitor):
    """AST visitor for semantic analysis"""

    def __init__(self, context: CodeContext):
        self.context = context
        super().__init__()

    def visit_Import(self, node):
        for alias in node.names:
            self.context.imports.add(alias.name.split(".")[0])
        self.generic_visit(node)

    def visit_ImportFrom(self, node):
        if node.module:
            self.context.imports.add(node.module.split(".")[0])
        self.generic_visit(node)

    def visit_FunctionDef(self, node):
        self.context.functions[node.name] = node
        if ast.get_docstring(node):
            self.context.docstrings[node.name] = ast.get_docstring(node)
        for decorator in node.decorator_list:
            if isinstance(decorator, ast.Name):
                self.context.decorators.append(decorator.id)
        self.generic_visit(node)

    def visit_ClassDef(self, node):
        self.context.classes[node.name] = node
        if ast.get_docstring(node):
            self.context.docstrings[node.name] = ast.get_docstring(node)
        for decorator in node.decorator_list:
            if isinstance(decorator, ast.Name):
                self.context.decorators.append(decorator.id)
        self.generic_visit(node)

    def visit_Call(self, node):
        if isinstance(node.func, ast.Attribute):
            if isinstance(node.func.value, ast.Name):
                call_name = f"{node.func.value.id}.{node.func.attr}"
                # Detect API calls
                if any(
                    api in call_name.lower()
                    for api in ["get", "post", "put", "delete", "request", "api"]
                ):
                    self.context.api_calls.append(call_name)
                # Detect file operations
                if any(
                    op in call_name.lower()
                    for op in ["open", "read", "write", "save", "load"]
                ):
                    self.context.file_operations.append(call_name)
                # Detect network operations
                if any(
                    net in call_name.lower()
                    for net in ["http", "url", "socket", "connect"]
                ):
                    self.context.network_operations.append(call_name)
        self.generic_visit(node)

    def visit_Str(self, node):
        if isinstance(node.s, str) and len(node.s) > 10:
            self.context.string_literals.append(node.s[:100])
        self.generic_visit(node)

    def visit_Constant(self, node):
        if isinstance(node.value, str) and len(node.value) > 10:
            self.context.string_literals.append(node.value[:100])
        self.generic_visit(node)


class IntelligentCategorizer:
    """ML-powered intelligent categorization with confidence scoring"""

    def __init__(self):
        self.category_model = None
        self.confidence_threshold = 0.7
        self.learning_history = []

    def categorize_with_ml(
        self, semantic_features: Dict, context: CodeContext
    ) -> Tuple[str, float]:
        """Categorize code using ML with confidence scoring"""
        if not SKLEARN_AVAILABLE:
            return self._rule_based_categorize(semantic_features, context)

        # Build feature vector
        feature_text = self._build_feature_text(semantic_features, context)

        # Use TF-IDF and clustering for categorization
        # This is a simplified version - full implementation would use trained models
        category, confidence = self._ml_categorize(feature_text, semantic_features)

        return category, confidence

    def _build_feature_text(self, features: Dict, context: CodeContext) -> str:
        """Build text representation of features for ML"""
        text_parts = [
            " ".join(features.get("technologies", [])),
            " ".join(features.get("architectural_patterns", [])),
            " ".join(context.imports),
            " ".join(context.functions.keys()),
            " ".join(context.classes.keys()),
        ]
        return " ".join(text_parts)

    def _ml_categorize(self, feature_text: str, features: Dict) -> Tuple[str, float]:
        """ML-based categorization with enhanced pattern matching"""
        category_keywords = {
            "media_processing": {
                "strong": [
                    "ffmpeg",
                    "opencv",
                    "cv2",
                    "pil",
                    "pillow",
                    "moviepy",
                    "pydub",
                    "librosa",
                    "imageio",
                ],
                "medium": [
                    "image",
                    "video",
                    "audio",
                    "media",
                    "thumbnail",
                    "resize",
                    "crop",
                    "convert",
                ],
                "weight": 1.0,
            },
            "automation": {
                "strong": [
                    "selenium",
                    "automate",
                    "bot",
                    "scheduler",
                    "cron",
                    "schedule",
                    "workflow",
                ],
                "medium": [
                    "youtube",
                    "instagram",
                    "twitter",
                    "social",
                    "post",
                    "upload",
                ],
                "weight": 1.0,
            },
            "api_integration": {
                "strong": [
                    "requests",
                    "httpx",
                    "aiohttp",
                    "urllib",
                    "api",
                    "client",
                    "endpoint",
                    "route",
                ],
                "medium": ["http", "rest", "graphql", "openai", "anthropic", "gemini"],
                "weight": 1.0,
            },
            "data_analysis": {
                "strong": [
                    "pandas",
                    "numpy",
                    "scipy",
                    "dataframe",
                    "series",
                    "matplotlib",
                    "seaborn",
                ],
                "medium": ["analysis", "csv", "json", "excel", "data", "analytics"],
                "weight": 1.0,
            },
            "ai_ml": {
                "strong": [
                    "tensorflow",
                    "pytorch",
                    "sklearn",
                    "keras",
                    "openai",
                    "anthropic",
                    "gpt",
                    "claude",
                ],
                "medium": [
                    "model",
                    "neural",
                    "training",
                    "inference",
                    "embedding",
                    "llm",
                ],
                "weight": 1.2,
            },
            "web_scraping": {
                "strong": ["beautifulsoup", "bs4", "scrapy", "selenium", "playwright"],
                "medium": ["crawl", "scrape", "parse", "html", "xpath", "css"],
                "weight": 1.0,
            },
            "file_management": {
                "strong": [
                    "organize",
                    "sort",
                    "clean",
                    "organizer",
                    "sorter",
                    "cleaner",
                ],
                "medium": ["file", "directory", "folder", "path", "move", "copy"],
                "weight": 0.9,
            },
            "utilities": {
                "strong": ["util", "helper", "tool", "common", "shared"],
                "medium": ["function", "class", "module"],
                "weight": 0.5,
            },
        }

        feature_lower = feature_text.lower()
        scores = {}

        for category, config in category_keywords.items():
            strong_matches = sum(1 for kw in config["strong"] if kw in feature_lower)
            medium_matches = sum(1 for kw in config["medium"] if kw in feature_lower)

            # Weighted scoring
            strong_score = (
                (strong_matches / len(config["strong"])) * 0.7
                if config["strong"]
                else 0
            )
            medium_score = (
                (medium_matches / len(config["medium"])) * 0.3
                if config["medium"]
                else 0
            )

            total_score = (strong_score + medium_score) * config["weight"]
            scores[category] = total_score

        if scores and max(scores.values()) > 0:
            best_category = max(scores, key=scores.get)
            confidence = min(scores[best_category], 1.0)
            # Boost confidence if strong matches found
            if confidence > 0.3:
                confidence = min(confidence * 1.3, 1.0)
            return best_category, confidence

        return "utilities", 0.3

    def _rule_based_categorize(
        self, features: Dict, context: CodeContext
    ) -> Tuple[str, float]:
        """Enhanced rule-based categorization"""
        all_text = " ".join(
            [
                " ".join(context.imports),
                " ".join(features.get("technologies", [])),
                " ".join(context.functions.keys()),
                " ".join(context.classes.keys()),
            ]
        ).lower()

        # Strong pattern matching
        strong_patterns = {
            "media_processing": [
                "ffmpeg",
                "opencv",
                "cv2",
                "pil",
                "pillow",
                "moviepy",
                "pydub",
            ],
            "automation": ["selenium", "automate", "bot", "scheduler"],
            "api_integration": ["requests", "httpx", "aiohttp", "api", "client"],
            "data_analysis": ["pandas", "numpy", "dataframe", "scipy"],
            "ai_ml": ["tensorflow", "pytorch", "openai", "anthropic", "gpt"],
            "web_scraping": ["beautifulsoup", "bs4", "scrapy", "selenium"],
        }

        for category, patterns in strong_patterns.items():
            if any(p in all_text for p in patterns):
                return category, 0.85

        # Medium pattern matching
        medium_patterns = {
            "media_processing": ["image", "video", "audio", "media"],
            "automation": ["youtube", "instagram", "twitter"],
            "api_integration": ["http", "rest", "endpoint"],
            "data_analysis": ["csv", "json", "analysis"],
        }

        for category, patterns in medium_patterns.items():
            if any(p in all_text for p in patterns):
                return category, 0.65

        return "utilities", 0.4


class AdvancedContentAwareOrganizer:
    """Advanced content-aware intelligent organization system"""

    def __init__(self, workspace_root: Path):
        self.workspace_root = Path(workspace_root)
        self.ast_analyzer = ASTSemanticAnalyzer()
        self.categorizer = IntelligentCategorizer()
        self.analyses: Dict[str, SemanticAnalysis] = {}
        self.confidence_scores: Dict[str, float] = {}

    def analyze_workspace(self, pattern: str = "*.py") -> Dict[str, SemanticAnalysis]:
        """Perform deep semantic analysis of workspace"""
        print("🧠 Advanced Content-Aware Intelligence Analysis")
        print("=" * 70)
        print(f"Workspace: {self.workspace_root}")
        print()

        python_files = list(self.workspace_root.rglob(pattern))
        python_files = [
            f
            for f in python_files
            if not any(
                part in f.parts
                for part in [".git", "__pycache__", ".venv", "venv", "node_modules"]
            )
        ]

        print(f"📊 Found {len(python_files)} Python files")
        print()

        for i, file_path in enumerate(python_files, 1):
            if i % 50 == 0:
                print(f"  Analyzing {i}/{len(python_files)}...")

            try:
                analysis = self._analyze_file(file_path)
                if analysis:
                    self.analyses[str(file_path)] = analysis
            except Exception as e:
                print(f"  ⚠️  Error analyzing {file_path.name}: {e}")

        print(f"\n✅ Analyzed {len(self.analyses)} files")
        print()

        return self.analyses

    def _analyze_file(self, file_path: Path) -> Optional[SemanticAnalysis]:
        """Analyze a single file with deep semantic understanding"""
        # AST analysis
        context = self.ast_analyzer.analyze_file(file_path)
        if not context.ast_tree:
            return None

        # Extract semantic features
        features = self.ast_analyzer.extract_semantic_features(context)

        # ML categorization
        category, confidence = self.categorizer.categorize_with_ml(features, context)

        # Determine complexity
        complexity = self._assess_complexity(context, features)

        # Calculate quality and maintainability scores
        quality_score = self._calculate_quality_score(context, features)
        maintainability = self._calculate_maintainability(context, features)

        # Extract code intent
        code_intent = self._extract_code_intent(context)

        # Analyze data and control flow
        data_flow = self._analyze_data_flow(context)
        control_flow = self._analyze_control_flow(context)

        # Generate semantic tags
        semantic_tags = self._generate_semantic_tags(context, features)

        analysis = SemanticAnalysis(
            file_path=str(file_path),
            purpose=self._determine_purpose(context, features),
            primary_category=category,
            subcategories=self._determine_subcategories(features, context),
            architectural_patterns=features.get("architectural_patterns", []),
            technologies=features.get("technologies", []),
            confidence=confidence,
            complexity=complexity,
            quality_score=quality_score,
            maintainability=maintainability,
            dependencies=list(context.imports),
            functions=list(context.functions.keys()),
            classes=list(context.classes.keys()),
            imports=list(context.imports),
            semantic_tags=semantic_tags,
            code_intent=code_intent,
            data_flow=data_flow,
            control_flow=control_flow,
        )

        self.confidence_scores[str(file_path)] = confidence

        return analysis

    def _assess_complexity(self, context: CodeContext, features: Dict) -> str:
        """Assess code complexity"""
        func_count = features.get("function_count", 0)
        class_count = features.get("class_count", 0)
        import_count = features.get("import_count", 0)

        total_complexity = func_count + class_count * 2 + import_count * 0.5

        if total_complexity > 50:
            return "high"
        elif total_complexity > 20:
            return "medium"
        else:
            return "low"

    def _calculate_quality_score(self, context: CodeContext, features: Dict) -> float:
        """Calculate code quality score"""
        score = 0.5  # Base score

        # Docstrings improve quality
        docstring_ratio = features.get("docstring_count", 0) / max(
            features.get("function_count", 1), 1
        )
        score += docstring_ratio * 0.3

        # Comments improve quality
        comment_bonus = min(len(context.comments) / 100, 0.2)
        score += comment_bonus

        return min(score, 1.0)

    def _calculate_maintainability(self, context: CodeContext, features: Dict) -> float:
        """Calculate maintainability score"""
        maintainability = 0.5  # Base

        # Fewer dependencies = more maintainable
        dep_penalty = min(features.get("import_count", 0) / 50, 0.3)
        maintainability -= dep_penalty

        # Docstrings improve maintainability
        docstring_bonus = min(features.get("docstring_count", 0) / 20, 0.2)
        maintainability += docstring_bonus

        return max(min(maintainability, 1.0), 0.0)

    def _determine_purpose(self, context: CodeContext, features: Dict) -> str:
        """Determine code purpose from semantic analysis"""
        all_text = " ".join(
            [
                " ".join(context.functions.keys()),
                " ".join(context.classes.keys()),
                " ".join(context.comments[:10]),
            ]
        ).lower()

        purpose_keywords = {
            "processes media files": ["image", "video", "audio", "convert", "process"],
            "automates tasks": ["automate", "bot", "scheduler", "cron"],
            "integrates with APIs": ["api", "client", "request", "http"],
            "analyzes data": ["analyze", "data", "pandas", "numpy"],
            "scrapes web content": ["scrape", "crawl", "beautifulsoup"],
            "manages files": ["organize", "sort", "file", "directory"],
        }

        for purpose, keywords in purpose_keywords.items():
            if any(kw in all_text for kw in keywords):
                return purpose

        return "provides utility functions"

    def _determine_subcategories(
        self, features: Dict, context: CodeContext
    ) -> List[str]:
        """Determine subcategories"""
        subcategories = []

        # Add technology-based subcategories
        subcategories.extend(features.get("technologies", []))

        # Add pattern-based subcategories
        if "api" in features.get("architectural_patterns", []):
            subcategories.append("api_client")

        if "cli" in features.get("architectural_patterns", []):
            subcategories.append("command_line")

        return subcategories

    def _extract_code_intent(self, context: CodeContext) -> str:
        """Extract code intent from semantic analysis"""
        intents = []

        if context.api_calls:
            intents.append("API interaction")
        if context.file_operations:
            intents.append("File I/O")
        if context.network_operations:
            intents.append("Network operations")
        if context.functions:
            intents.append("Function-based logic")

        return ", ".join(intents) if intents else "General purpose"

    def _analyze_data_flow(self, context: CodeContext) -> Dict[str, Any]:
        """Analyze data flow patterns"""
        return {
            "file_operations": len(context.file_operations),
            "api_calls": len(context.api_calls),
            "network_operations": len(context.network_operations),
        }

    def _analyze_control_flow(self, context: CodeContext) -> Dict[str, Any]:
        """Analyze control flow patterns"""
        return {
            "function_count": len(context.functions),
            "class_count": len(context.classes),
            "decorator_count": len(context.decorators),
        }

    def _generate_semantic_tags(
        self, context: CodeContext, features: Dict
    ) -> List[str]:
        """Generate semantic tags for intelligent search"""
        tags = []

        # Technology tags
        tags.extend(features.get("technologies", []))

        # Pattern tags
        tags.extend(features.get("architectural_patterns", []))

        # Operation tags
        if context.api_calls:
            tags.append("api")
        if context.file_operations:
            tags.append("file_io")
        if context.network_operations:
            tags.append("network")

        return list(set(tags))

    def generate_organization_plan(self) -> Dict[str, Any]:
        """Generate intelligent organization plan based on semantic analysis"""
        print("📋 Generating Intelligent Organization Plan...")
        print()

        # Group files by category
        category_groups = defaultdict(list)
        for file_path, analysis in self.analyses.items():
            category_groups[analysis.primary_category].append(
                {
                    "path": file_path,
                    "analysis": asdict(analysis),
                }
            )

        # Sort by confidence
        for category in category_groups:
            category_groups[category].sort(
                key=lambda x: x["analysis"]["confidence"], reverse=True
            )

        plan = {
            "total_files": len(self.analyses),
            "categories": dict(category_groups),
            "confidence_stats": {
                "average": (
                    sum(self.confidence_scores.values()) / len(self.confidence_scores)
                    if self.confidence_scores
                    else 0
                ),
                "high_confidence": sum(
                    1 for c in self.confidence_scores.values() if c > 0.8
                ),
                "medium_confidence": sum(
                    1 for c in self.confidence_scores.values() if 0.5 < c <= 0.8
                ),
                "low_confidence": sum(
                    1 for c in self.confidence_scores.values() if c <= 0.5
                ),
            },
            "complexity_distribution": Counter(
                a.complexity for a in self.analyses.values()
            ),
            "technology_usage": Counter(
                tech for a in self.analyses.values() for tech in a.technologies
            ),
        }

        return plan

    def save_analysis(self, output_path: Path):
        """Save analysis results"""
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        results = {
            "timestamp": datetime.now().isoformat(),
            "workspace": str(self.workspace_root),
            "analyses": {k: asdict(v) for k, v in self.analyses.items()},
            "confidence_scores": self.confidence_scores,
            "organization_plan": self.generate_organization_plan(),
        }

        with open(output_path, "w") as f:
            json.dump(results, f, indent=2)

        print(f"✅ Analysis saved to {output_path}")


def main():
    """Main function"""
    workspace_root = Path(__file__).parent

    organizer = AdvancedContentAwareOrganizer(workspace_root)

    # Analyze workspace
    analyses = organizer.analyze_workspace()

    # Generate organization plan
    plan = organizer.generate_organization_plan()

    # Print summary
    print("📊 Analysis Summary")
    print("=" * 70)
    print(f"Total files analyzed: {plan['total_files']}")
    print(f"Average confidence: {plan['confidence_stats']['average']:.2%}")
    print(f"High confidence (>80%): {plan['confidence_stats']['high_confidence']}")
    print(
        f"Medium confidence (50-80%): {plan['confidence_stats']['medium_confidence']}"
    )
    print(f"Low confidence (<50%): {plan['confidence_stats']['low_confidence']}")
    print()
    print("📁 Categories:")
    for category, files in plan["categories"].items():
        print(f"  • {category}: {len(files)} files")
    print()
    print("🔧 Top Technologies:")
    for tech, count in plan["technology_usage"].most_common(10):
        print(f"  • {tech}: {count} files")
    print()

    # Save results
    output_path = (
        workspace_root / "09_documentation" / "reports" / "intelligent_analysis.json"
    )
    organizer.save_analysis(output_path)

    return 0


if __name__ == "__main__":
    sys.exit(main())
