#!/usr/bin/env python
"""
Script to find empty templates that extend base.html and add an "Under Development" message.

This script:
1. Scans all HTML templates in the project
2. Identifies templates that extend base.html
3. Checks if they are empty or have minimal content
4. Adds a professional "Under Development" message to empty templates
"""

import os
import re
from pathlib import Path

# Base directory (project root)
BASE_DIR = Path(__file__).parent

# Template directories to scan
TEMPLATE_DIRS = [
    BASE_DIR / "home" / "templates",
    BASE_DIR / "services" / "templates",
    BASE_DIR / "industries" / "templates",
    BASE_DIR / "insights" / "templates",
    BASE_DIR / "about" / "templates",
    BASE_DIR / "careers" / "templates",
    BASE_DIR / "investors" / "templates",
]

# Under development message template
UNDER_DEVELOPMENT_MESSAGE = """<!-- Hero Section -->
<section class="relative bg-white pt-24 pb-12 lg:pt-32 lg:pb-16 overflow-hidden">
    <div class="absolute inset-0 opacity-[0.02]" style="background-image: radial-gradient(circle at 1px 1px, rgb(0,0,0) 1px, transparent 0); background-size: 40px 40px;"></div>
    
    <div class="max-w-[1920px] mx-auto px-4 sm:px-6 lg:px-8 xl:px-12 relative z-10">
        <div class="max-w-7xl mx-auto">
            <div class="max-w-4xl mx-auto">
                <!-- Breadcrumb -->
                <nav class="mb-8" aria-label="Breadcrumb">
                    <ol class="inline-flex items-center space-x-2 text-sm">
                        <li><a href="{% url 'home:index' %}" class="text-gray-600 hover:text-gray-900">Home</a></li>
                        <li><span class="mx-2 text-gray-400">/</span></li>
                        <li class="text-gray-900 font-medium">Page</li>
                    </ol>
                </nav>
                
                <!-- Hero Content -->
                <div class="space-y-6">
                    <h1 class="text-5xl sm:text-6xl lg:text-7xl xl:text-8xl font-bold text-gray-900 leading-[1.1] tracking-tight">
                        Under Development
                    </h1>
                    
                    <p class="text-xl sm:text-2xl text-gray-600 leading-relaxed max-w-3xl font-light">
                        This page is currently under development. We're working hard to bring you great content. Please check back soon!
                    </p>
                </div>
            </div>
        </div>
    </div>
</section>

<!-- Under Development Message -->
<section class="py-20 lg:py-28 bg-white">
    <div class="max-w-[1920px] mx-auto px-4 sm:px-6 lg:px-8 xl:px-12">
        <div class="max-w-4xl mx-auto">
            <div class="bg-gray-50 border border-gray-200 rounded-lg p-12 text-center">
                <div class="w-20 h-20 bg-gray-900 rounded-full flex items-center justify-center mx-auto mb-6">
                    <svg class="w-10 h-10 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="2">
                        <path stroke-linecap="round" stroke-linejoin="round" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                    </svg>
                </div>
                <h2 class="text-3xl font-bold text-gray-900 mb-4">Page Coming Soon</h2>
                <p class="text-lg text-gray-600 mb-8 max-w-2xl mx-auto">
                    We're currently working on this page to provide you with the best possible experience. 
                    Thank you for your patience!
                </p>
                <a href="{% url 'home:index' %}" class="inline-flex items-center px-6 py-3 bg-gray-900 text-white rounded-md font-semibold hover:bg-gray-800">
                    Return to Home
                    <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="2">
                        <path stroke-linecap="round" stroke-linejoin="round" d="M13 7l5 5m0 0l-5 5m5-5H6" />
                    </svg>
                </a>
            </div>
        </div>
    </div>
</section>
"""


def is_empty_template(content):
    """
    Check if a template is empty or has minimal content.
    A template is considered empty if it only contains:
    - Extends statement
    - Block tags (title, content, etc.)
    - Comments
    - Whitespace
    """
    # Remove comments
    content = re.sub(r'<!--.*?-->', '', content, flags=re.DOTALL)
    
    # Remove Django template tags but keep their structure
    # Replace {% ... %} with placeholder
    content = re.sub(r'{%\s*.*?\s*%}', '', content)
    
    # Remove whitespace
    content = content.strip()
    
    # Check if there's any meaningful HTML content
    # Look for HTML tags (excluding comments)
    html_tags = re.findall(r'<[^!][^>]*>', content)
    
    # If only extends and block tags exist, and no HTML content, it's empty
    return len(html_tags) == 0 or len(content) < 50


def extends_base_html(content):
    """Check if template extends base.html"""
    return '{% extends "base.html" %}' in content or '{% extends \'base.html\' %}' in content


def get_page_title_from_filename(filepath):
    """Extract a readable page title from the filename"""
    filename = filepath.stem
    # Convert snake_case to Title Case
    title = filename.replace('_', ' ').replace('-', ' ').title()
    return title


def update_template(filepath):
    """Update an empty template with under development message"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check if it's empty (even if it doesn't extend base.html yet)
        if not is_empty_template(content):
            return False, "Template has content"
        
        # Extract title block if exists
        title_match = re.search(r'{%\s*block\s+title\s*%}(.*?){%\s*endblock\s*%}', content, re.DOTALL)
        if title_match:
            page_title = title_match.group(1).strip()
            # Remove - NextMenta if it exists
            page_title = re.sub(r'\s*-\s*NextMenta\s*$', '', page_title).strip()
        else:
            page_title = get_page_title_from_filename(filepath)
        
        # Check if it already extends base.html
        already_extends = extends_base_html(content)
        
        # Build new content
        if already_extends:
            # Template already extends base.html, just update content block
            # Check if content block exists
            if '{% block content %}' in content:
                # Replace content block
                content_pattern = r'{%\s*block\s+content\s*%}.*?{%\s*endblock\s*%}'
                new_content_block = """{% block content %}

""" + UNDER_DEVELOPMENT_MESSAGE + """

{% endblock %}"""
                new_content = re.sub(content_pattern, new_content_block, content, flags=re.DOTALL)
            else:
                # Add content block before endblock
                new_content = content.rstrip()
                if not new_content.endswith('{% endblock %}'):
                    new_content += "\n\n{% block content %}\n\n" + UNDER_DEVELOPMENT_MESSAGE + "\n\n{% endblock %}"
                else:
                    new_content = new_content.replace('{% endblock %}', 
                        '{% block content %}\n\n' + UNDER_DEVELOPMENT_MESSAGE + '\n\n{% endblock %}\n{% endblock %}', 1)
        else:
            # Template doesn't extend base.html, add everything
            new_content = """{% extends "base.html" %}

{% block title %}""" + page_title + """ - NextMenta{% endblock %}

{% block content %}

""" + UNDER_DEVELOPMENT_MESSAGE + """

{% endblock %}
"""
        
        # Write updated content
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        return True, "Updated successfully"
    
    except Exception as e:
        return False, f"Error: {str(e)}"


def main():
    """Main function to scan and update templates"""
    updated_files = []
    skipped_files = []
    error_files = []
    
    print("=" * 70)
    print("Template Update Script - Adding 'Under Development' Messages")
    print("=" * 70)
    print()
    
    # Find all HTML templates
    for template_dir in TEMPLATE_DIRS:
        if not template_dir.exists():
            continue
        
        print(f"Scanning: {template_dir}")
        
        # Find all HTML files recursively
        for html_file in template_dir.rglob("*.html"):
            # Skip component files and base templates
            if "components" in str(html_file) or "base.html" in str(html_file):
                continue
            
            relative_path = html_file.relative_to(BASE_DIR)
            print(f"  Checking: {relative_path}", end=" ... ")
            
            success, message = update_template(html_file)
            
            if success:
                updated_files.append(relative_path)
                print("✓ UPDATED")
            elif "has content" in message:
                skipped_files.append((relative_path, message))
                print("⊘ SKIPPED (has content)")
            else:
                error_files.append((relative_path, message))
                print(f"✗ ERROR: {message}")
    
    print()
    print("=" * 70)
    print("Summary")
    print("=" * 70)
    print(f"✓ Updated: {len(updated_files)}")
    print(f"⊘ Skipped: {len(skipped_files)}")
    print(f"✗ Errors: {len(error_files)}")
    print()
    
    if updated_files:
        print("Updated Files:")
        for file in updated_files:
            print(f"  - {file}")
        print()
    
    if error_files:
        print("Files with Errors:")
        for file, error in error_files:
            print(f"  - {file}: {error}")
        print()


if __name__ == "__main__":
    main()

