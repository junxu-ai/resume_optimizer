#!/usr/bin/env python3
# Test script for the enhanced resume generator

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.utils import get_resume_types, get_job_categories, get_job_subcategories, generate_resume_prompt
from app.word_generator import create_resume_document, create_document_buffer

def test_resume_types():
    print("Testing resume types...")
    resume_types = get_resume_types()
    print(f"Found {len(resume_types)} resume types:")
    for key, value in resume_types.items():
        print(f"  - {key}: {value['name']} - {value['description']}")
    print()

def test_job_categories():
    print("Testing job categories...")
    job_categories = get_job_categories()
    print(f"Found {len(job_categories)} job categories:")
    for key, value in job_categories.items():
        print(f"  - {key}: {value['name']}")
        subcategories = get_job_subcategories(key)
        print(f"    Subcategories: {len(subcategories)} items")
    print()

def test_prompt_generation():
    print("Testing prompt generation...")
    sample_data = {
        'name': 'John Doe',
        'experience': 'Software Developer at TechCorp for 3 years',
        'education': 'Bachelor of Computer Science',
        'skills': 'Python, JavaScript, React, SQL'
    }
    
    prompt = generate_resume_prompt(
        resume_data=sample_data,
        resume_type='chronological',
        job_category='technology',
        job_description='Looking for a senior developer with Python experience'
    )
    
    print("Generated prompt (first 200 chars):")
    print(prompt[:200] + "...")
    print()

def test_word_generation():
    print("Testing Word document generation...")
    
    sample_resume = '''John Doe
Software Developer

PROFESSIONAL SUMMARY
Experienced software developer with 3+ years of experience in Python and web development.

EXPERIENCE
Software Developer - TechCorp (2021-2024)
• Developed web applications using Python and React
• Collaborated with cross-functional teams
• Improved application performance by 30%

EDUCATION
Bachelor of Computer Science
Tech University (2021)

SKILLS
• Programming: Python, JavaScript, SQL
• Frameworks: React, Flask, Django
• Tools: Git, Docker, AWS'''
    
    try:
        doc = create_resume_document(sample_resume, "John Doe")
        buffer = create_document_buffer(doc)
        print(f"✅ Word document created successfully! Buffer size: {len(buffer.getvalue())} bytes")
    except Exception as e:
        print(f"❌ Error creating Word document: {str(e)}")
    print()

def main():
    print("=" * 50)
    print("RESUME GENERATOR ENHANCED FEATURES TEST")
    print("=" * 50)
    print()
    
    test_resume_types()
    test_job_categories()
    test_prompt_generation()
    test_word_generation()
    
    print("=" * 50)
    print("All tests completed! ✅")
    print("=" * 50)

if __name__ == '__main__':
    main()