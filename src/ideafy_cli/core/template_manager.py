import os
import json
from pathlib import Path

TEMPLATES_DIR = os.path.expanduser("~/.ideafy_cli/templates")

class TemplateManager:
    def __init__(self):
        self._ensure_templates_dir()
        self._create_default_templates()
    
    def _ensure_templates_dir(self):
        """Create templates directory if it doesn't exist."""
        os.makedirs(TEMPLATES_DIR, exist_ok=True)
    
    def _create_default_templates(self):
        """Create default template files if they don't exist."""
        default_templates = {
            "blog-post": {
                "name": "Blog Post Workflow",
                "description": "Generate, improve, and summarize a blog post",
                "steps": [
                    {"pattern": "create_newsletter_entry", "description": "Generate initial draft"},
                    {"pattern": "improve_writing", "description": "Polish the writing"},
                    {"pattern": "create_summary", "description": "Create summary"}
                ]
            },
            "code-review": {
                "name": "Code Review Workflow",
                "description": "Review code, explain it, and suggest improvements",
                "steps": [
                    {"pattern": "review_code", "description": "Review the code"},
                    {"pattern": "explain_code", "description": "Explain complex parts"},
                    {"pattern": "improve_writing", "description": "Suggest improvements"}
                ]
            },
            "research-analysis": {
                "name": "Research Analysis Workflow",
                "description": "Analyze research paper comprehensively",
                "steps": [
                    {"pattern": "analyze_paper", "description": "Analyze the paper"},
                    {"pattern": "extract_wisdom", "description": "Extract key insights"},
                    {"pattern": "create_summary", "description": "Summarize findings"}
                ]
            },
            "content-creation": {
                "name": "Content Creation Workflow",
                "description": "Create and refine content",
                "steps": [
                    {"pattern": "write_essay", "description": "Write initial content"},
                    {"pattern": "improve_writing", "description": "Improve quality"},
                    {"pattern": "create_5_sentence_summary", "description": "Create brief summary"}
                ]
            }
        }
        
        for template_id, template_data in default_templates.items():
            template_file = os.path.join(TEMPLATES_DIR, f"{template_id}.json")
            if not os.path.exists(template_file):
                with open(template_file, 'w') as f:
                    json.dump(template_data, f, indent=2)
    
    def list_templates(self):
        """List all available templates."""
        templates = []
        for file in Path(TEMPLATES_DIR).glob("*.json"):
            try:
                with open(file, 'r') as f:
                    data = json.load(f)
                    templates.append((file.stem, data.get("name", file.stem), data.get("description", "")))
            except:
                continue
        return sorted(templates, key=lambda x: x[0])
    
    def get_template(self, template_id):
        """Get a specific template."""
        template_file = os.path.join(TEMPLATES_DIR, f"{template_id}.json")
        if os.path.exists(template_file):
            with open(template_file, 'r') as f:
                return json.load(f)
        return None
    
    def save_template(self, template_id, template_data):
        """Save a custom template."""
        template_file = os.path.join(TEMPLATES_DIR, f"{template_id}.json")
        with open(template_file, 'w') as f:
            json.dump(template_data, f, indent=2)
        return True
