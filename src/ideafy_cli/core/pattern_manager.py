from importlib import resources
import os
import json
import re

class PatternManager:
    @staticmethod
    def list_patterns():
        """Lists all available patterns."""
        try:
            package_patterns = resources.files('ideafy_cli').joinpath('patterns')
            patterns = [d.name for d in package_patterns.iterdir() if d.is_dir()]
            return sorted(patterns)
        except FileNotFoundError:
            return []
    
    @staticmethod
    def get_pattern_info():
        """Returns a dict of pattern names to descriptions."""
        patterns = PatternManager.list_patterns()
        pattern_info = {}
        for pattern in patterns:
            desc = PatternManager.get_pattern_description(pattern)
            pattern_info[pattern] = desc
        return pattern_info

    @staticmethod
    def get_pattern_description(pattern_name):
        """Extract a short description from the pattern's system.md file."""
        try:
            pattern_dir = PatternManager.get_pattern_path(pattern_name)
            if not pattern_dir:
                return "No description available"
            
            system_prompt_path = pattern_dir.joinpath("system.md")
            if not system_prompt_path.is_file():
                return "No description available"
            
            content = system_prompt_path.read_text()
            
            # Try to extract a meaningful description
            # Look for "IDENTITY and PURPOSE" or similar sections
            lines = content.split('\n')
            
            # Find the first paragraph after the title
            in_section = False
            description_lines = []
            
            for line in lines:
                stripped = line.strip()
                
                # Skip empty lines and titles
                if not stripped or stripped.startswith('#'):
                    if 'PURPOSE' in stripped or 'IDENTITY' in stripped:
                        in_section = True
                    continue
                
                # Collect description lines
                if in_section and stripped:
                    description_lines.append(stripped)
                    if len(' '.join(description_lines)) > 80:  # Stop after ~80 chars
                        break
            
            if description_lines:
                desc = ' '.join(description_lines)
                # Truncate to reasonable length
                if len(desc) > 100:
                    desc = desc[:97] + "..."
                return desc
            
            # Fallback: return pattern name in title case
            return pattern_name.replace('_', ' ').title()
            
        except Exception:
            return "No description available"

    @staticmethod
    def get_pattern_path(pattern_name):
        try:
            package_patterns = resources.files('ideafy_cli').joinpath('patterns')
            pattern_dir = package_patterns.joinpath(pattern_name)
            if pattern_dir.is_dir():
                return pattern_dir
            return None
        except FileNotFoundError:
            return None

    @staticmethod
    def get_system_prompt(pattern_name):
        pattern_dir = PatternManager.get_pattern_path(pattern_name)
        if pattern_dir:
            system_prompt_path = pattern_dir.joinpath("system.md")
            if system_prompt_path.is_file():
                return system_prompt_path.read_text()
        return None

    @staticmethod
    def get_strategy_prompt(strategy_name):
        if not strategy_name:
            return ""
        try:
            package_strategies = resources.files('ideafy_cli').joinpath('strategies')
            strategy_path = package_strategies.joinpath(f"{strategy_name}.json")
            if strategy_path.is_file():
                strategy_data = json.loads(strategy_path.read_text())
                return strategy_data.get("prompt", "")
        except FileNotFoundError:
            pass
        return ""
    
    @staticmethod
    def search_patterns(query):
        """Search patterns by name or description."""
        query_lower = query.lower()
        all_patterns = PatternManager.get_pattern_info()
        
        results = []
        for pattern, description in all_patterns.items():
            # Calculate match score
            score = 0
            
            # Exact name match
            if query_lower == pattern.lower():
                score = 100
            # Name contains query
            elif query_lower in pattern.lower():
                score = 80
            # Description contains query
            elif query_lower in description.lower():
                score = 60
            # Fuzzy match on name (simple substring matching)
            elif any(word in pattern.lower() for word in query_lower.split()):
                score = 40
            
            if score > 0:
                results.append((pattern, description, score))
        
        # Sort by score descending
        results.sort(key=lambda x: x[2], reverse=True)
        
        # Return top 20 results
        return [(pattern, desc) for pattern, desc, score in results[:20]]

