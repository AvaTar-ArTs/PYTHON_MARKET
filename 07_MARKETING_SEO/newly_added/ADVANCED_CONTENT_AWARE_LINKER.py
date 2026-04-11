#!/usr/bin/env python3
"""
Advanced Content-Aware Multi-Depth Parent-Folder Intelligence Linker
For Hookmark Integration

This system uses:
- AST-based code analysis for semantic understanding
- Multi-depth parent folder context awareness
- Content-aware pattern recognition
- Intelligent relationship mapping
- Confidence scoring for link suggestions
"""

import os
import ast
import json
import re
from pathlib import Path
from typing import Dict, List, Tuple, Set, Optional
from collections import defaultdict
from dataclasses import dataclass, asdict
from datetime import datetime

# Try to import advanced analysis libraries
try:
    import tree_sitter

    HAS_TREE_SITTER = True
except ImportError:
    HAS_TREE_SITTER = False

try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity

    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False


@dataclass
class FileContext:
    """Multi-depth context for a file"""

    file_path: str
    file_name: str
    parent_dir: str
    grandparent_dir: str
    project_root: Optional[str]
    file_type: str
    content_type: str  # code, config, doc, data, etc.
    language: Optional[str]
    dependencies: List[str]
    imports: List[str]
    exports: List[str]
    functions: List[str]
    classes: List[str]
    config_keys: List[str]
    env_vars: List[str]
    keywords: List[str]
    semantic_tags: List[str]
    parent_folder_intelligence: Dict[str, any]
    confidence_score: float


@dataclass
class LinkSuggestion:
    """Intelligent link suggestion with confidence"""

    source_file: str
    target_file: str
    link_type: str  # dependency, pattern, config, doc, etc.
    confidence: float
    reasoning: str
    tags: List[str]
    parent_context_match: bool
    semantic_similarity: float


class ASTCodeAnalyzer:
    """Advanced AST-based code analysis"""

    def __init__(self):
        self.supported_languages = {
            ".py": self._analyze_python,
            ".js": self._analyze_javascript,
            ".ts": self._analyze_typescript,
            ".jsx": self._analyze_javascript,
            ".tsx": self._analyze_typescript,
        }

    def analyze(self, file_path: str) -> Dict:
        """Analyze code file using AST"""
        ext = Path(file_path).suffix
        if ext not in self.supported_languages:
            return {}

        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()

            return self.supported_languages[ext](content, file_path)
        except Exception as e:
            return {"error": str(e)}

    def _analyze_python(self, content: str, file_path: str) -> Dict:
        """Deep Python AST analysis"""
        try:
            tree = ast.parse(content)
            analyzer = PythonASTAnalyzer()
            return analyzer.analyze(tree, content)
        except SyntaxError:
            return {"error": "syntax_error"}
        except Exception as e:
            return {"error": str(e)}

    def _analyze_javascript(self, content: str, file_path: str) -> Dict:
        """JavaScript/TypeScript analysis (simplified)"""
        imports = re.findall(r"import\s+.*?\s+from\s+['\"](.*?)['\"]", content)
        requires = re.findall(r"require\(['\"](.*?)['\"]\)", content)
        functions = re.findall(r"function\s+(\w+)", content)
        classes = re.findall(r"class\s+(\w+)", content)

        return {
            "imports": imports + requires,
            "functions": functions,
            "classes": classes,
            "language": "javascript",
        }

    def _analyze_typescript(self, content: str, file_path: str) -> Dict:
        """TypeScript analysis"""
        return self._analyze_javascript(content, file_path)


class PythonASTAnalyzer(ast.NodeVisitor):
    """Deep Python AST visitor for semantic analysis"""

    def __init__(self):
        self.imports = []
        self.functions = []
        self.classes = []
        self.decorators = []
        self.api_endpoints = []
        self.database_queries = []
        self.config_keys = []
        self.env_vars = []

    def analyze(self, tree: ast.AST, content: str) -> Dict:
        """Perform complete AST analysis"""
        self.visit(tree)

        # Additional semantic analysis
        self._extract_api_patterns(content)
        self._extract_database_patterns(content)
        self._extract_config_patterns(content)

        return {
            "imports": self.imports,
            "functions": self.functions,
            "classes": self.classes,
            "decorators": self.decorators,
            "api_endpoints": self.api_endpoints,
            "database_queries": self.database_queries,
            "config_keys": self.config_keys,
            "env_vars": self.env_vars,
            "language": "python",
        }

    def visit_Import(self, node):
        for alias in node.names:
            self.imports.append(alias.name)

    def visit_ImportFrom(self, node):
        module = node.module or ""
        for alias in node.names:
            self.imports.append(f"{module}.{alias.name}")

    def visit_FunctionDef(self, node):
        self.functions.append(node.name)
        # Check for decorators
        for decorator in node.decorator_list:
            if isinstance(decorator, ast.Name):
                self.decorators.append(decorator.id)

    def visit_ClassDef(self, node):
        self.classes.append(node.name)

    def _extract_api_patterns(self, content: str):
        """Extract API endpoint patterns"""
        # Flask routes
        patterns = [
            (r'@app\.route\([\'"](.*?)[\'"]', "flask_route"),
            (r'@router\.(get|post|put|delete)\([\'"](.*?)[\'"]', "fastapi_route"),
            (r'\.(get|post|put|delete)\([\'"](.*?)[\'"]', "express_route"),
        ]
        for pattern, route_type in patterns:
            matches = re.findall(pattern, content)
            for match in matches:
                if isinstance(match, tuple):
                    self.api_endpoints.append(match[-1])
                else:
                    self.api_endpoints.append(match)

    def _extract_database_patterns(self, content: str):
        """Extract database query patterns"""
        patterns = [
            r"\.(query|execute|fetchall|fetchone)\([^)]+\)",
            r"SELECT.*?FROM",
            r"INSERT INTO.*?VALUES",
            r"UPDATE.*?SET",
        ]
        for pattern in patterns:
            matches = re.findall(pattern, content, re.IGNORECASE | re.DOTALL)
            self.database_queries.extend(matches)

    def _extract_config_patterns(self, content: str):
        """Extract configuration and environment variable patterns"""
        # Environment variables
        env_patterns = [
            r'os\.getenv\([\'"](.*?)[\'"]',
            r'os\.environ\[[\'"](.*?)[\'"]',
            r"process\.env\.(\w+)",
            r"\$\{(\w+)\}",
        ]
        for pattern in env_patterns:
            matches = re.findall(pattern, content)
            self.env_vars.extend(matches)

        # Config keys
        config_patterns = [
            r'config\[[\'"](.*?)[\'"]',
            r'CONFIG\[[\'"](.*?)[\'"]',
            r"settings\.(\w+)",
        ]
        for pattern in config_patterns:
            matches = re.findall(pattern, content)
            self.config_keys.extend(matches)


class MultiDepthParentFolderIntelligence:
    """Advanced parent folder context analysis"""

    def __init__(self, workspace_root: str):
        self.workspace_root = Path(workspace_root)
        self.folder_intelligence = {}

    def analyze_file_context(self, file_path: str) -> Dict:
        """Analyze multi-depth parent folder context"""
        path = Path(file_path)

        # Multi-depth analysis
        parent = path.parent
        grandparent = parent.parent if parent != Path(".") else None
        project_root = self._find_project_root(path)

        context = {
            "file_name": path.name,
            "parent_dir": parent.name if parent != Path(".") else "",
            "parent_path": str(parent),
            "grandparent_dir": grandparent.name if grandparent else "",
            "grandparent_path": str(grandparent) if grandparent else "",
            "project_root": str(project_root) if project_root else None,
            "depth_from_root": len(path.relative_to(self.workspace_root).parts) - 1,
            "folder_hierarchy": self._get_folder_hierarchy(path),
            "sibling_files": self._get_sibling_files(path),
            "parent_folder_type": self._classify_parent_folder(parent),
            "project_type": (
                self._classify_project(project_root) if project_root else None
            ),
        }

        return context

    def _find_project_root(self, file_path: Path) -> Optional[Path]:
        """Find project root by looking for markers"""
        current = file_path.parent

        project_markers = [
            "package.json",
            "requirements.txt",
            "setup.py",
            "pyproject.toml",
            "Cargo.toml",
            "go.mod",
            "pom.xml",
            "build.gradle",
            "README.md",
            ".git",
            "docker-compose.yml",
        ]

        while current != current.parent:
            for marker in project_markers:
                if (current / marker).exists():
                    return current
            current = current.parent

        return None

    def _get_folder_hierarchy(self, file_path: Path) -> List[str]:
        """Get complete folder hierarchy"""
        parts = file_path.relative_to(self.workspace_root).parts[:-1]
        return list(parts)

    def _get_sibling_files(self, file_path: Path) -> List[str]:
        """Get sibling files for context"""
        parent = file_path.parent
        siblings = []
        for sibling in parent.iterdir():
            if sibling.is_file() and sibling != file_path:
                siblings.append(sibling.name)
        return siblings[:10]  # Limit to 10

    def _classify_parent_folder(self, folder: Path) -> str:
        """Classify parent folder type"""
        name = folder.name.lower()

        if any(x in name for x in ["test", "spec", "__tests__"]):
            return "test"
        elif any(x in name for x in ["src", "lib", "app", "backend", "frontend"]):
            return "source"
        elif any(x in name for x in ["doc", "docs", "documentation"]):
            return "documentation"
        elif any(x in name for x in ["config", "conf", "settings"]):
            return "configuration"
        elif any(x in name for x in ["script", "bin", "tools"]):
            return "scripts"
        else:
            return "other"

    def _classify_project(self, project_root: Path) -> Optional[str]:
        """Classify project type"""
        if not project_root:
            return None

        # Check for project markers
        if (project_root / "package.json").exists():
            return "nodejs"
        elif (project_root / "requirements.txt").exists() or (
            project_root / "setup.py"
        ).exists():
            return "python"
        elif (project_root / "Cargo.toml").exists():
            return "rust"
        elif (project_root / "go.mod").exists():
            return "go"
        elif (project_root / "docker-compose.yml").exists():
            return "docker"
        else:
            return "unknown"


class ContentAwareLinker:
    """Main content-aware intelligent linker"""

    def __init__(self, workspace_root: str):
        self.workspace_root = Path(workspace_root)
        self.ast_analyzer = ASTCodeAnalyzer()
        self.folder_intelligence = MultiDepthParentFolderIntelligence(workspace_root)
        self.file_contexts: Dict[str, FileContext] = {}
        self.link_suggestions: List[LinkSuggestion] = []

        # Semantic similarity if available
        self.vectorizer = None
        if HAS_SKLEARN:
            self.vectorizer = TfidfVectorizer(max_features=100, stop_words="english")

    def analyze_workspace(self, max_files: int = 1000) -> Dict:
        """Analyze entire workspace with content awareness"""
        print(f"🔍 Analyzing workspace: {self.workspace_root}")

        code_extensions = {".py", ".js", ".ts", ".jsx", ".tsx", ".java", ".go", ".rs"}
        config_extensions = {".json", ".yaml", ".yml", ".toml", ".env", ".config"}
        doc_extensions = {".md", ".txt", ".rst", ".adoc"}

        files_analyzed = 0
        for root, dirs, files in os.walk(self.workspace_root):
            # Skip hidden and common ignore patterns
            dirs[:] = [
                d
                for d in dirs
                if not d.startswith(".")
                and d not in ["node_modules", "__pycache__", ".git"]
            ]

            for file in files:
                if files_analyzed >= max_files:
                    break

                file_path = Path(root) / file
                ext = file_path.suffix.lower()

                # Analyze relevant files
                if ext in code_extensions | config_extensions | doc_extensions:
                    context = self._analyze_file(file_path)
                    if context:
                        self.file_contexts[str(file_path)] = context
                        files_analyzed += 1
                        if files_analyzed % 50 == 0:
                            print(f"  Analyzed {files_analyzed} files...")

            if files_analyzed >= max_files:
                break

        print(f"✅ Analyzed {len(self.file_contexts)} files")
        return {"files_analyzed": len(self.file_contexts)}

    def _analyze_file(self, file_path: Path) -> Optional[FileContext]:
        """Analyze single file with full context"""
        try:
            # AST analysis for code files
            ast_data = {}
            if file_path.suffix in [".py", ".js", ".ts", ".jsx", ".tsx"]:
                ast_data = self.ast_analyzer.analyze(str(file_path))

            # Folder intelligence
            folder_context = self.folder_intelligence.analyze_file_context(
                str(file_path)
            )

            # Determine content type
            content_type = self._determine_content_type(file_path, ast_data)

            # Extract keywords and semantic tags
            keywords = self._extract_keywords(file_path, ast_data)
            semantic_tags = self._generate_semantic_tags(
                file_path, ast_data, folder_context
            )

            return FileContext(
                file_path=str(file_path),
                file_name=file_path.name,
                parent_dir=folder_context["parent_dir"],
                grandparent_dir=folder_context["grandparent_dir"],
                project_root=folder_context["project_root"],
                file_type=file_path.suffix,
                content_type=content_type,
                language=ast_data.get("language"),
                dependencies=ast_data.get("imports", []),
                imports=ast_data.get("imports", []),
                exports=ast_data.get("exports", []),
                functions=ast_data.get("functions", []),
                classes=ast_data.get("classes", []),
                config_keys=ast_data.get("config_keys", []),
                env_vars=ast_data.get("env_vars", []),
                keywords=keywords,
                semantic_tags=semantic_tags,
                parent_folder_intelligence=folder_context,
                confidence_score=0.0,  # Will be calculated during linking
            )
        except Exception as e:
            print(f"⚠️  Error analyzing {file_path}: {e}")
            return None

    def _determine_content_type(self, file_path: Path, ast_data: Dict) -> str:
        """Determine content type from file and AST"""
        name = file_path.name.lower()

        if "test" in name or "spec" in name:
            return "test"
        elif (
            "config" in name
            or "settings" in name
            or file_path.suffix in [".env", ".config", ".yaml", ".yml"]
        ):
            return "config"
        elif file_path.suffix in [".md", ".txt", ".rst"]:
            return "documentation"
        elif ast_data.get("api_endpoints"):
            return "api"
        elif ast_data.get("database_queries"):
            return "database"
        elif file_path.suffix in [".py", ".js", ".ts"]:
            return "code"
        else:
            return "other"

    def _extract_keywords(self, file_path: Path, ast_data: Dict) -> List[str]:
        """Extract keywords from file"""
        keywords = []

        # From filename
        name_parts = file_path.stem.split("_") + file_path.stem.split("-")
        keywords.extend([p.lower() for p in name_parts if len(p) > 2])

        # From AST
        if ast_data.get("functions"):
            keywords.extend([f.lower() for f in ast_data["functions"]])
        if ast_data.get("classes"):
            keywords.extend([c.lower() for c in ast_data["classes"]])

        return list(set(keywords))[:20]  # Limit to 20 unique keywords

    def _generate_semantic_tags(
        self, file_path: Path, ast_data: Dict, folder_context: Dict
    ) -> List[str]:
        """Generate semantic tags based on content and context"""
        tags = []

        # Content-based tags
        if ast_data.get("api_endpoints"):
            tags.append("api")
        if ast_data.get("database_queries"):
            tags.append("database")
        if "auth" in file_path.name.lower() or "auth" in str(file_path):
            tags.append("authentication")
        if "payment" in file_path.name.lower() or "stripe" in str(file_path):
            tags.append("payment")

        # Context-based tags
        if folder_context["parent_folder_type"] == "test":
            tags.append("test")
        if folder_context["project_type"]:
            tags.append(f"project-{folder_context['project_type']}")

        # Pattern tags
        if ast_data.get("decorators"):
            tags.append("decorated")
        if ast_data.get("classes"):
            tags.append("object-oriented")

        return list(set(tags))

    def generate_link_suggestions(
        self, source_file: str, max_suggestions: int = 10
    ) -> List[LinkSuggestion]:
        """Generate intelligent link suggestions for a file"""
        if source_file not in self.file_contexts:
            return []

        source_context = self.file_contexts[source_file]
        suggestions = []

        # 1. Dependency-based links
        for dep in source_context.dependencies:
            matches = self._find_dependency_matches(dep, source_file)
            for match, confidence in matches:
                suggestions.append(
                    LinkSuggestion(
                        source_file=source_file,
                        target_file=match,
                        link_type="dependency",
                        confidence=confidence,
                        reasoning=f"Import dependency: {dep}",
                        tags=["dependency", "import"],
                        parent_context_match=self._check_parent_context_match(
                            source_context, self.file_contexts.get(match)
                        ),
                        semantic_similarity=0.0,
                    )
                )

        # 2. Pattern-based links (similar files)
        pattern_matches = self._find_pattern_matches(source_context, source_file)
        for match, confidence, reasoning in pattern_matches:
            suggestions.append(
                LinkSuggestion(
                    source_file=source_file,
                    target_file=match,
                    link_type="pattern",
                    confidence=confidence,
                    reasoning=reasoning,
                    tags=["pattern", "similar"],
                    parent_context_match=self._check_parent_context_match(
                        source_context, self.file_contexts.get(match)
                    ),
                    semantic_similarity=self._calculate_semantic_similarity(
                        source_context, self.file_contexts.get(match)
                    ),
                )
            )

        # 3. Config-based links
        config_matches = self._find_config_matches(source_context, source_file)
        for match, confidence in config_matches:
            suggestions.append(
                LinkSuggestion(
                    source_file=source_file,
                    target_file=match,
                    link_type="config",
                    confidence=confidence,
                    reasoning="Configuration file relationship",
                    tags=["config", "environment"],
                    parent_context_match=True,
                    semantic_similarity=0.0,
                )
            )

        # 4. Documentation links
        doc_matches = self._find_documentation_matches(source_context, source_file)
        for match, confidence in doc_matches:
            suggestions.append(
                LinkSuggestion(
                    source_file=source_file,
                    target_file=match,
                    link_type="documentation",
                    confidence=confidence,
                    reasoning="Documentation relationship",
                    tags=["documentation", "docs"],
                    parent_context_match=True,
                    semantic_similarity=0.0,
                )
            )

        # Sort by confidence and return top suggestions
        suggestions.sort(key=lambda x: x.confidence, reverse=True)
        return suggestions[:max_suggestions]

    def _find_dependency_matches(
        self, dependency: str, source_file: str
    ) -> List[Tuple[str, float]]:
        """Find files that match a dependency"""
        matches = []
        source_path = Path(source_file)

        # Try to resolve relative imports
        if dependency.startswith("."):
            # Relative import - check same directory and parent
            parent_dir = source_path.parent
            possible_paths = [
                parent_dir / f"{dependency.replace('.', '').replace('/', '')}.py",
                parent_dir.parent
                / f"{dependency.replace('.', '').replace('/', '')}.py",
            ]
            for path in possible_paths:
                if path.exists() and str(path) in self.file_contexts:
                    matches.append((str(path), 0.9))

        # Check for files with matching names
        dep_name = dependency.split(".")[-1]
        for file_path, context in self.file_contexts.items():
            if file_path == source_file:
                continue
            file_name = Path(file_path).stem
            if dep_name.lower() == file_name.lower():
                matches.append((file_path, 0.8))
            elif dep_name.lower() in file_name.lower():
                matches.append((file_path, 0.6))

        return matches

    def _find_pattern_matches(
        self, source_context: FileContext, source_file: str
    ) -> List[Tuple[str, float, str]]:
        """Find files with similar patterns"""
        matches = []

        # Match by semantic tags
        source_tags = set(source_context.semantic_tags)
        for file_path, context in self.file_contexts.items():
            if file_path == source_file:
                continue

            # Calculate similarity
            target_tags = set(context.semantic_tags)
            tag_overlap = len(source_tags & target_tags)
            tag_union = len(source_tags | target_tags)
            similarity = tag_overlap / tag_union if tag_union > 0 else 0

            if similarity > 0.3:  # Threshold
                # Check for similar functions/classes
                func_similarity = self._calculate_function_similarity(
                    source_context.functions, context.functions
                )
                class_similarity = self._calculate_function_similarity(
                    source_context.classes, context.classes
                )

                combined_similarity = (
                    similarity * 0.5 + func_similarity * 0.3 + class_similarity * 0.2
                )

                if combined_similarity > 0.4:
                    source_funcs = set(source_context.functions)
                    target_funcs = set(context.functions)
                    source_classes = set(source_context.classes)
                    target_classes = set(context.classes)
                    shared_funcs = len(source_funcs & target_funcs)
                    shared_classes = len(source_classes & target_classes)
                    reasoning = (
                        f"Similar pattern: {tag_overlap} shared tags, "
                        f"{shared_funcs} shared functions, {shared_classes} shared classes"
                    )
                    matches.append((file_path, combined_similarity, reasoning))

        return matches

    def _find_config_matches(
        self, source_context: FileContext, source_file: str
    ) -> List[Tuple[str, float]]:
        """Find configuration files related to source"""
        matches = []
        source_path = Path(source_file)
        project_root = source_context.project_root

        if not project_root:
            return matches

        # Look for common config files in project root
        config_files = [
            "package.json",
            "requirements.txt",
            ".env",
            ".env.example",
            "config.json",
            "settings.json",
            "docker-compose.yml",
        ]

        for config_file in config_files:
            config_path = Path(project_root) / config_file
            if config_path.exists() and str(config_path) in self.file_contexts:
                matches.append((str(config_path), 0.9))

        # Check for .env.d files if using env vars
        if source_context.env_vars:
            env_d_path = Path.home() / ".env.d"
            if env_d_path.exists():
                for env_file in env_d_path.glob("*.env"):
                    matches.append((str(env_file), 0.7))

        return matches

    def _find_documentation_matches(
        self, source_context: FileContext, source_file: str
    ) -> List[Tuple[str, float]]:
        """Find documentation files related to source"""
        matches = []
        source_path = Path(source_file)
        project_root = source_context.project_root

        if not project_root:
            return matches

        # Look for README and docs
        doc_files = ["README.md", "README.txt", "docs", "documentation"]
        for doc_file in doc_files:
            doc_path = Path(project_root) / doc_file
            if doc_path.exists():
                if doc_path.is_file() and str(doc_path) in self.file_contexts:
                    matches.append((str(doc_path), 0.9))
                elif doc_path.is_dir():
                    # Look for files in docs directory
                    for sub_doc in doc_path.rglob("*.md"):
                        if str(sub_doc) in self.file_contexts:
                            matches.append((str(sub_doc), 0.7))

        return matches

    def _check_parent_context_match(
        self, source: FileContext, target: Optional[FileContext]
    ) -> bool:
        """Check if parent context matches"""
        if not target:
            return False

        # Same project
        if source.project_root == target.project_root:
            return True

        # Similar folder structure
        source_hierarchy = source.parent_folder_intelligence.get("folder_hierarchy", [])
        target_hierarchy = target.parent_folder_intelligence.get("folder_hierarchy", [])

        if len(source_hierarchy) > 0 and len(target_hierarchy) > 0:
            # Check if they share common parent folders
            common_depth = 0
            for i, (s, t) in enumerate(zip(source_hierarchy, target_hierarchy)):
                if s == t:
                    common_depth += 1
                else:
                    break
            return common_depth >= 2

        return False

    def _calculate_semantic_similarity(
        self, source: FileContext, target: Optional[FileContext]
    ) -> float:
        """Calculate semantic similarity between files"""
        if not target:
            return 0.0

        # Keyword overlap
        source_keywords = set(source.keywords)
        target_keywords = set(target.keywords)
        keyword_overlap = len(source_keywords & target_keywords)
        keyword_union = len(source_keywords | target_keywords)
        keyword_sim = keyword_overlap / keyword_union if keyword_union > 0 else 0

        # Tag overlap
        source_tags = set(source.semantic_tags)
        target_tags = set(target.semantic_tags)
        tag_overlap = len(source_tags & target_tags)
        tag_union = len(source_tags | target_tags)
        tag_sim = tag_overlap / tag_union if tag_union > 0 else 0

        return keyword_sim * 0.6 + tag_sim * 0.4

    def _calculate_function_similarity(
        self, source_funcs: List[str], target_funcs: List[str]
    ) -> float:
        """Calculate similarity based on function names"""
        if not source_funcs or not target_funcs:
            return 0.0

        source_set = set(source_funcs)
        target_set = set(target_funcs)
        overlap = len(source_set & target_set)
        union = len(source_set | target_set)

        return overlap / union if union > 0 else 0

    def export_hookmark_links(self, output_file: str, min_confidence: float = 0.6):
        """Export link suggestions as Hookmark-compatible format"""
        all_links = []

        for file_path in self.file_contexts.keys():
            suggestions = self.generate_link_suggestions(file_path)
            for suggestion in suggestions:
                if suggestion.confidence >= min_confidence:
                    all_links.append(
                        {
                            "source": suggestion.source_file,
                            "target": suggestion.target_file,
                            "type": suggestion.link_type,
                            "confidence": suggestion.confidence,
                            "tags": suggestion.tags,
                            "reasoning": suggestion.reasoning,
                        }
                    )

        with open(output_file, "w") as f:
            json.dump(all_links, f, indent=2)

        print(f"✅ Exported {len(all_links)} link suggestions to {output_file}")
        return all_links


def main():
    """Main execution"""
    import argparse

    parser = argparse.ArgumentParser(
        description="Advanced Content-Aware Hookmark Linker"
    )
    parser.add_argument("workspace", help="Workspace root directory")
    parser.add_argument(
        "--max-files", type=int, default=500, help="Maximum files to analyze"
    )
    parser.add_argument(
        "--output", default="hookmark_links.json", help="Output file for links"
    )
    parser.add_argument(
        "--min-confidence", type=float, default=0.6, help="Minimum confidence threshold"
    )
    parser.add_argument(
        "--analyze-file", help="Analyze specific file and show suggestions"
    )

    args = parser.parse_args()

    linker = ContentAwareLinker(args.workspace)

    if args.analyze_file:
        # Analyze single file
        context = linker._analyze_file(Path(args.analyze_file))
        if context:
            print(f"\n📄 File Context:")
            print(json.dumps(asdict(context), indent=2))

            suggestions = linker.generate_link_suggestions(args.analyze_file)
            print(f"\n🔗 Link Suggestions ({len(suggestions)}):")
            for sug in suggestions:
                print(f"  → {sug.target_file}")
                print(f"    Type: {sug.link_type}, Confidence: {sug.confidence:.2f}")
                print(f"    Reasoning: {sug.reasoning}")
                print(f"    Tags: {', '.join(sug.tags)}")
                print()
    else:
        # Full workspace analysis
        linker.analyze_workspace(max_files=args.max_files)
        linker.export_hookmark_links(args.output, min_confidence=args.min_confidence)
        print(f"\n✅ Analysis complete! Check {args.output} for link suggestions.")


if __name__ == "__main__":
    main()
