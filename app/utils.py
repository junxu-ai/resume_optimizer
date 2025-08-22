# Resume generator utility functions and data structures

RESUME_TYPES = {
    'chronological': {
        'name': 'Chronological',
        'description': 'Lists work experience in reverse chronological order',
        'best_for': 'Traditional career progression'
    },
    'functional': {
        'name': 'Functional',
        'description': 'Emphasizes skills and abilities over work history',
        'best_for': 'Career changers or gaps in employment'
    },
    'combination': {
        'name': 'Combination',
        'description': 'Combines chronological and functional formats',
        'best_for': 'Experienced professionals with diverse skills'
    },
    'targeted': {
        'name': 'Targeted',
        'description': 'Customized specifically for a particular job',
        'best_for': 'Specific job applications'
    }
}

JOB_CATEGORIES = {
    'technology': {
        'name': 'Technology',
        'subcategories': [
            'Software Development',
            'Data Science',
            'Cybersecurity',
            'DevOps',
            'Mobile Development',
            'Web Development',
            'AI/Machine Learning',
            'Cloud Computing',
            'Database Administration',
            'IT Support'
        ]
    },
    'business': {
        'name': 'Business',
        'subcategories': [
            'Management',
            'Marketing',
            'Sales',
            'Business Analysis',
            'Project Management',
            'Consulting',
            'Operations',
            'Strategy',
            'Finance',
            'Human Resources'
        ]
    },
    'healthcare': {
        'name': 'Healthcare',
        'subcategories': [
            'Nursing',
            'Medical Practice',
            'Healthcare Administration',
            'Medical Research',
            'Pharmacy',
            'Mental Health',
            'Physical Therapy',
            'Medical Technology',
            'Public Health',
            'Healthcare IT'
        ]
    },
    'education': {
        'name': 'Education',
        'subcategories': [
            'Teaching',
            'Educational Administration',
            'Curriculum Development',
            'Training and Development',
            'Academic Research',
            'Student Services',
            'Educational Technology',
            'Special Education',
            'Adult Education',
            'Educational Consulting'
        ]
    },
    'creative': {
        'name': 'Creative',
        'subcategories': [
            'Graphic Design',
            'Content Writing',
            'Digital Marketing',
            'Video Production',
            'Photography',
            'User Experience (UX)',
            'Creative Direction',
            'Social Media',
            'Advertising',
            'Brand Management'
        ]
    },
    'engineering': {
        'name': 'Engineering',
        'subcategories': [
            'Software Engineering',
            'Mechanical Engineering',
            'Electrical Engineering',
            'Civil Engineering',
            'Chemical Engineering',
            'Aerospace Engineering',
            'Environmental Engineering',
            'Biomedical Engineering',
            'Industrial Engineering',
            'Systems Engineering'
        ]
    }
}

def get_resume_types():
    """Return all available resume types"""
    return RESUME_TYPES

def get_job_categories():
    """Return all available job categories"""
    return JOB_CATEGORIES

def get_job_subcategories(category):
    """Return subcategories for a specific job category"""
    return JOB_CATEGORIES.get(category, {}).get('subcategories', [])

def generate_resume_prompt(resume_data, resume_type, job_category, job_description=None):
    """Generate an enhanced prompt for AI resume generation"""
    
    prompt_base = f"""Create a professional {RESUME_TYPES.get(resume_type, {}).get('name', 'standard')} resume for a {JOB_CATEGORIES.get(job_category, {}).get('name', 'general')} professional with the following details:

Name: {resume_data.get('name', '')}
Experience: {resume_data.get('experience', '')}
Education: {resume_data.get('education', '')}
Skills: {resume_data.get('skills', '')}
"""

    if job_description:
        prompt_base += f"""
Job Description/Requirements: {job_description}

Please tailor the resume content to match the job requirements, highlighting relevant skills and experience that align with the job description.
"""

    prompt_base += f"""
Resume Type: {RESUME_TYPES.get(resume_type, {}).get('description', '')}

Format the resume in a professional manner with clear sections. Structure it according to the {resume_type} format:
- For chronological: Emphasize work history in reverse chronological order
- For functional: Focus on skills and achievements grouped by competency
- For combination: Balance chronological work history with skill-based sections
- For targeted: Specifically align content with the job requirements

Include these sections as appropriate:
1. Professional Summary/Objective
2. Core Competencies/Skills
3. Professional Experience (with quantifiable achievements)
4. Education
5. Additional relevant sections (Certifications, Projects, etc.)

Make the content compelling, achievement-focused, and tailored to the {job_category} field."""

    return prompt_base