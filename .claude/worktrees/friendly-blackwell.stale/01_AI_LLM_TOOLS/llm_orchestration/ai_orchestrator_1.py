#!/usr/bin/env python3
"""
AI Orchestrator - Unified Workflow Engine
XEO AVATARARTS AI Ecosystem Integration

Routes tasks to appropriate AI tools:
- Claude: Primary coding and technical analysis
- Qwen: Business strategy and specialized agents
- aider-env: Integrated AI-assisted development
"""

import os
import sys
import json
import subprocess
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any, Optional
import argparse

class AIOrchestrator:
    """Unified AI workflow orchestration engine"""

    def __init__(self):
        self.root = Path("/Users/steven/AVATARARTS")
        self.ai_tools = {
            'claude': {
                'path': '/Users/steven/.claude',
                'capabilities': ['coding', 'technical_analysis', 'debugging', 'architecture'],
                'strengths': ['Code quality', 'Technical depth', 'Problem solving'],
                'response_time': 'medium'
            },
            'qwen': {
                'path': '/Users/steven/.qwen',
                'capabilities': ['business_strategy', 'content_creation', 'research', 'planning'],
                'strengths': ['Strategic thinking', 'Business insights', 'Creative content'],
                'response_time': 'fast'
            },
            'aider': {
                'path': str(self.root / 'code' / 'aider-env'),
                'capabilities': ['code_editing', 'refactoring', 'implementation', 'testing'],
                'strengths': ['Direct code changes', 'Version control integration', 'Production ready'],
                'response_time': 'slow'
            }
        }

    def route_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Route task to appropriate AI tool based on content analysis

        Args:
            task: Dictionary containing:
                - type: Task type (code, strategy, content, etc.)
                - content: Task description/content
                - priority: Task priority (high, medium, low)
                - context: Additional context

        Returns:
            Routing decision with recommended tool and reasoning
        """
        task_type = task.get('type', 'general')
        content = task.get('content', '').lower()
        priority = task.get('priority', 'medium')

        # Analyze content for keywords and patterns
        content_analysis = self._analyze_content(content)

        # Route based on task type and content analysis
        routing_decision = self._make_routing_decision(task_type, content_analysis, priority)

        return {
            'task': task,
            'routing': routing_decision,
            'timestamp': datetime.now().isoformat(),
            'orchestrator': 'XEO AI Orchestrator v1.0'
        }

    def _analyze_content(self, content: str) -> Dict[str, Any]:
        """Analyze content to understand requirements"""
        analysis = {
            'technical_terms': 0,
            'business_terms': 0,
            'creative_terms': 0,
            'code_patterns': 0,
            'strategy_keywords': [],
            'technical_keywords': [],
            'content_length': len(content),
            'complexity_score': 0
        }

        # Technical keywords
        technical_keywords = [
            'function', 'class', 'import', 'def ', 'api', 'database', 'algorithm',
            'debug', 'error', 'exception', 'variable', 'method', 'interface',
            'python', 'javascript', 'code', 'programming', 'development'
        ]

        # Business keywords
        business_keywords = [
            'strategy', 'business', 'market', 'revenue', 'customer', 'sales',
            'marketing', 'growth', 'competition', 'analysis', 'planning',
            'budget', 'roi', 'profit', 'venture', 'startup', 'enterprise'
        ]

        # Creative keywords
        creative_keywords = [
            'content', 'writing', 'design', 'creative', 'story', 'narrative',
            'brand', 'message', 'audience', 'engagement', 'social media'
        ]

        for keyword in technical_keywords:
            if keyword in content:
                analysis['technical_terms'] += 1
                analysis['technical_keywords'].append(keyword)

        for keyword in business_keywords:
            if keyword in content:
                analysis['business_terms'] += 1
                analysis['strategy_keywords'].append(keyword)

        for keyword in creative_keywords:
            if keyword in content:
                analysis['creative_terms'] += 1

        # Detect code patterns
        code_indicators = ['```', 'def ', 'class ', 'import ', 'from ', 'print(']
        for indicator in code_indicators:
            analysis['code_patterns'] += content.count(indicator)

        # Calculate complexity
        analysis['complexity_score'] = min(100, (
            analysis['technical_terms'] * 2 +
            analysis['business_terms'] * 1.5 +
            analysis['creative_terms'] * 1 +
            analysis['code_patterns'] * 3
        ))

        return analysis

    def _make_routing_decision(self, task_type: str, analysis: Dict[str, Any], priority: str) -> Dict[str, Any]:
        """Make intelligent routing decision"""

        # Default routing logic
        if task_type == 'code' or analysis['technical_terms'] > analysis['business_terms']:
            primary_tool = 'aider'
            reasoning = "Technical task with code patterns - best handled by integrated development AI"

        elif task_type == 'strategy' or analysis['business_terms'] > analysis['technical_terms']:
            primary_tool = 'qwen'
            reasoning = "Business/strategy focus - leveraging specialized business AI capabilities"

        elif task_type == 'analysis' or analysis['complexity_score'] > 60:
            primary_tool = 'claude'
            reasoning = "Complex analysis requiring deep technical understanding"

        elif task_type == 'content' or analysis['creative_terms'] > 5:
            primary_tool = 'qwen'
            reasoning = "Creative content task - utilizing business AI's content capabilities"

        else:
            # Fallback based on priority
            if priority == 'high':
                primary_tool = 'claude'
                reasoning = "High priority task - using most reliable AI assistant"
            else:
                primary_tool = 'qwen'
                reasoning = "General task - using fast, versatile business AI"

        # Consider response time for high priority tasks
        if priority == 'high' and self.ai_tools[primary_tool]['response_time'] == 'slow':
            backup_tool = 'claude' if primary_tool != 'claude' else 'qwen'
            reasoning += f" (with {backup_tool} as backup for faster initial response)"

        return {
            'primary_tool': primary_tool,
            'reasoning': reasoning,
            'confidence': self._calculate_confidence(analysis),
            'estimated_time': self._estimate_completion_time(primary_tool, analysis),
            'alternatives': self._get_alternatives(primary_tool),
            'next_steps': self._get_next_steps(primary_tool)
        }

    def _calculate_confidence(self, analysis: Dict[str, Any]) -> float:
        """Calculate confidence in routing decision"""
        base_confidence = 70.0

        # Increase confidence based on clear signals
        if analysis['technical_terms'] > 5 or analysis['code_patterns'] > 3:
            base_confidence += 20
        elif analysis['business_terms'] > 5:
            base_confidence += 15
        elif analysis['creative_terms'] > 3:
            base_confidence += 10

        # Decrease confidence for mixed signals
        mixed_signals = sum([
            1 for count in [analysis['technical_terms'], analysis['business_terms'], analysis['creative_terms']]
            if count > 2
        ])

        if mixed_signals > 1:
            base_confidence -= (mixed_signals - 1) * 10

        return min(95.0, max(50.0, base_confidence))

    def _estimate_completion_time(self, tool: str, analysis: Dict[str, Any]) -> str:
        """Estimate task completion time"""
        base_times = {
            'claude': '15-30 minutes',
            'qwen': '5-15 minutes',
            'aider': '30-90 minutes'
        }

        time = base_times.get(tool, '15-45 minutes')

        # Adjust for complexity
        if analysis['complexity_score'] > 70:
            time = time.replace('15-30', '30-60').replace('5-15', '15-30').replace('30-90', '60-120')

        return time

    def _get_alternatives(self, primary: str) -> List[str]:
        """Get alternative AI tools"""
        all_tools = ['claude', 'qwen', 'aider']
        return [tool for tool in all_tools if tool != primary]

    def _get_next_steps(self, tool: str) -> List[str]:
        """Get next steps for using the recommended tool"""
        steps = {
            'claude': [
                "Open Claude interface in .claude directory",
                "Paste task description and context",
                "Review and iterate on AI suggestions",
                "Apply approved changes manually"
            ],
            'qwen': [
                "Access Qwen through .qwen directory",
                "Use appropriate specialized agent for your task",
                "Leverage conversation history for consistency",
                "Export results for integration"
            ],
            'aider': [
                "Navigate to AVATARARTS/code/aider-env",
                "Activate virtual environment: source bin/activate",
                "Run: aider your_file.py",
                "AI will directly edit code with version control"
            ]
        }

        return steps.get(tool, ["Access the recommended AI tool", "Provide task context", "Review and apply suggestions"])

    def execute_workflow(self, task: Dict[str, Any], auto_execute: bool = False) -> Dict[str, Any]:
        """
        Execute complete AI workflow

        Args:
            task: Task definition
            auto_execute: Whether to automatically execute the workflow

        Returns:
            Complete workflow execution results
        """
        routing = self.route_task(task)

        workflow_result = {
            'routing': routing,
            'execution': {},
            'status': 'routed',
            'recommendations': []
        }

        if auto_execute:
            # In a real implementation, this would execute the AI tools
            workflow_result['execution'] = {
                'attempted': True,
                'tool': routing['routing']['primary_tool'],
                'status': 'mock_execution',
                'message': 'Automatic execution not yet implemented - manual execution required'
            }
            workflow_result['status'] = 'completed'

        # Generate recommendations
        workflow_result['recommendations'] = self._generate_recommendations(routing)

        return workflow_result

    def _generate_recommendations(self, routing: Dict[str, Any]) -> List[str]:
        """Generate workflow recommendations"""
        recommendations = []

        primary_tool = routing['routing']['primary_tool']
        task = routing['task']

        # Tool-specific recommendations
        if primary_tool == 'aider':
            recommendations.extend([
                "Ensure your code is committed before starting aider session",
                "Use clear, specific instructions for best results",
                "Review AI-generated code carefully before committing"
            ])
        elif primary_tool == 'claude':
            recommendations.extend([
                "Provide comprehensive context about your codebase",
                "Ask for explanations of complex solutions",
                "Use follow-up questions to refine understanding"
            ])
        elif primary_tool == 'qwen':
            recommendations.extend([
                "Specify which specialized agent to use",
                "Reference previous conversations for consistency",
                "Request structured outputs for business deliverables"
            ])

        # General recommendations
        if task.get('priority') == 'high':
            recommendations.append("Consider parallel execution with multiple AI tools for critical tasks")

        if task.get('type') == 'code':
            recommendations.append("Test AI-generated code thoroughly before deployment")

        return recommendations

    def get_orchestrator_status(self) -> Dict[str, Any]:
        """Get current status of AI orchestration system"""
        return {
            'timestamp': datetime.now().isoformat(),
            'version': '1.0.0',
            'active_tools': len([t for t in self.ai_tools.values() if Path(t['path']).exists()]),
            'total_tools': len(self.ai_tools),
            'capabilities': {
                'task_routing': True,
                'workflow_orchestration': True,
                'performance_monitoring': False,  # Not yet implemented
                'auto_execution': False  # Not yet implemented
            },
            'health_status': 'operational'
        }


def main():
    """Command-line interface for AI Orchestrator"""
    parser = argparse.ArgumentParser(description="XEO AI Orchestrator - Unified AI Workflow")
    parser.add_argument('task', help='Task description')
    parser.add_argument('--type', choices=['code', 'strategy', 'content', 'analysis', 'general'],
                       default='general', help='Task type')
    parser.add_argument('--priority', choices=['high', 'medium', 'low'],
                       default='medium', help='Task priority')
    parser.add_argument('--execute', action='store_true', help='Auto-execute workflow')

    args = parser.parse_args()

    orchestrator = AIOrchestrator()

    # Create task definition
    task = {
        'type': args.type,
        'content': args.task,
        'priority': args.priority,
        'context': 'Command line execution'
    }

    # Execute workflow
    result = orchestrator.execute_workflow(task, args.execute)

    # Display results
    print("🤖 XEO AI ORCHESTRATOR")
    print("=" * 40)

    routing = result['routing']['routing']
    print(f"🎯 Recommended AI Tool: {routing['primary_tool'].upper()}")
    print(f"📊 Confidence: {routing['confidence']:.1f}%")
    print(f"⏱️  Estimated Time: {routing['estimated_time']}")
    print(f"💡 Reasoning: {routing['reasoning']}")

    print("
📋 NEXT STEPS:"    for i, step in enumerate(routing['next_steps'], 1):
        print(f"   {i}. {step}")

    if result['recommendations']:
        print("
💡 RECOMMENDATIONS:"        for rec in result['recommendations']:
            print(f"   • {rec}")

    # Show orchestrator status
    status = orchestrator.get_orchestrator_status()
    print("
📊 SYSTEM STATUS:"    print(f"   Tools Active: {status['active_tools']}/{status['total_tools']}")
    print(f"   Health: {status['health_status'].upper()}")


if __name__ == "__main__":
    main()