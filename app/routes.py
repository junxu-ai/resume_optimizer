from flask import render_template, request, jsonify, send_file, flash, redirect, url_for
from app import app
from openai import OpenAI
import os
from datetime import datetime
from app.utils import get_resume_types, get_job_categories, generate_resume_prompt
from app.file_handler import save_uploaded_file, extract_text_from_file, cleanup_uploaded_file, validate_file_size
from app.word_generator import create_resume_document, create_document_buffer

# Initialize OpenAI client
try:
    api_key = app.config.get('OPENAI_API_KEY')
    if not api_key or api_key == 'your_openai_api_key_here':
        print("WARNING: OpenAI API key not configured. Please set OPENAI_API_KEY in your .env file.")
        client = None
    else:
        client = OpenAI(api_key=api_key)
except Exception as e:
    print(f"Error initializing OpenAI client: {str(e)}")
    client = None

def generate_demo_resume(data, resume_type, job_category):
    """Generate a demo resume when OpenAI API is not available"""
    name = data.get('name', 'John Doe')
    experience = data.get('experience', 'Professional experience details')
    education = data.get('education', 'Educational background')
    skills = data.get('skills', 'Professional skills')
    
    return f"""{name}
Professional Resume ({resume_type.title()} Format)

PROFESSIONAL SUMMARY
Dynamic {job_category} professional with extensive experience and proven track record of success. Committed to delivering exceptional results and driving organizational growth.

PROFESSIONAL EXPERIENCE
{experience}

• Led cross-functional teams to deliver high-impact projects
• Implemented innovative solutions that improved efficiency by 25%
• Collaborated with stakeholders to achieve strategic objectives
• Mentored junior team members and facilitated knowledge transfer

EDUCATION
{education}

• Relevant coursework in industry best practices
• Continuous learning and professional development
• Industry certifications and specialized training

CORE COMPETENCIES
{skills}

• Strategic planning and execution
• Problem-solving and analytical thinking
• Communication and leadership
• Project management and team collaboration

NOTE: This is a demo resume generated without AI enhancement. 
For fully personalized, AI-optimized resumes, please configure your OpenAI API key.
"""

@app.route('/')
def index():
    resume_types = get_resume_types()
    job_categories = get_job_categories()
    return render_template('index.html', 
                         resume_types=resume_types, 
                         job_categories=job_categories)

@app.route('/api/job-subcategories/<category>')
def get_job_subcategories(category):
    """API endpoint to get job subcategories for a specific category"""
    from app.utils import get_job_subcategories
    subcategories = get_job_subcategories(category)
    return jsonify({'subcategories': subcategories})

@app.route('/generate_resume', methods=['POST'])
def generate_resume():
    try:
        # Handle both form data and JSON data
        if request.content_type.startswith('multipart/form-data'):
            data = request.form.to_dict()
            jd_file = request.files.get('job_description_file')
        else:
            data = request.json
            jd_file = None
        
        # Validate required fields
        required_fields = ['name', 'experience', 'education', 'skills', 'resume_type', 'job_category']
        for field in required_fields:
            if not data.get(field):
                return jsonify({"error": f"Missing required field: {field}"}), 400
        
        # Extract job description from uploaded file if provided
        job_description = data.get('job_description', '')
        if jd_file and jd_file.filename:
            if not validate_file_size(jd_file):
                return jsonify({"error": "File size too large. Maximum 5MB allowed."}), 400
            
            file_path = save_uploaded_file(jd_file)
            if file_path:
                extracted_text = extract_text_from_file(file_path)
                if extracted_text:
                    job_description = extracted_text
                cleanup_uploaded_file(file_path)
        
        # Generate enhanced prompt
        prompt = generate_resume_prompt(
            resume_data=data,
            resume_type=data['resume_type'],
            job_category=data['job_category'],
            job_description=job_description if job_description.strip() else None
        )
        
        # Check if OpenAI client is available
        if not client:
            # Demo mode - generate sample resume content
            print("Running in demo mode - generating sample resume")
            resume_content = generate_demo_resume(data, data['resume_type'], data['job_category'])
        else:
            # Call OpenAI API
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are an expert resume writer with extensive experience in creating compelling, ATS-friendly resumes across various industries. Focus on creating professional, well-structured content that highlights achievements and quantifiable results."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=3000,
                temperature=0.5
            )
            resume_content = response.choices[0].message.content
        
        return jsonify({
            "resume": resume_content,
            "resume_type": data['resume_type'],
            "job_category": data['job_category']
        })
        
    except Exception as e:
        print(f"Error generating resume: {str(e)}")
        return jsonify({"error": f"Failed to generate resume: {str(e)}"}), 500

@app.route('/download_word', methods=['POST'])
def download_word():
    """Generate and download resume as Word document"""
    try:
        data = request.json
        resume_content = data.get('resume_content', '')
        applicant_name = data.get('applicant_name', 'Resume')
        
        if not resume_content:
            return jsonify({"error": "No resume content provided"}), 400
        
        # Create Word document
        doc = create_resume_document(resume_content, applicant_name)
        
        # Create document buffer
        doc_buffer = create_document_buffer(doc)
        
        # Generate filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{applicant_name.replace(' ', '_')}_Resume_{timestamp}.docx"
        
        return send_file(
            doc_buffer,
            as_attachment=True,
            download_name=filename,
            mimetype='application/vnd.openxmlformats-officedocument.wordprocessingml.document'
        )
        
    except Exception as e:
        print(f"Error generating Word document: {str(e)}")
        return jsonify({"error": f"Failed to generate Word document: {str(e)}"}), 500

@app.errorhandler(413)
def too_large(e):
    return jsonify({"error": "File too large. Maximum size is 16MB."}), 413 