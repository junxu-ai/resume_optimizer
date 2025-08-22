import os
import io
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.shared import OxmlElement, qn
from flask import current_app

def create_resume_document(resume_content, applicant_name="Resume"):
    """Create a Word document from resume content"""
    
    # Create a new document
    doc = Document()
    
    # Set document margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.5)
        section.bottom_margin = Inches(0.5)
        section.left_margin = Inches(0.7)
        section.right_margin = Inches(0.7)
    
    # Add custom styles
    add_custom_styles(doc)
    
    # Parse and format the resume content
    format_resume_content(doc, resume_content, applicant_name)
    
    return doc

def add_custom_styles(doc):
    """Add custom styles to the document"""
    
    styles = doc.styles
    
    # Create heading style for name
    try:
        name_style = styles.add_style('Resume Name', WD_STYLE_TYPE.PARAGRAPH)
        name_style.font.name = 'Calibri'
        name_style.font.size = Pt(18)
        name_style.font.bold = True
        name_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        name_style.paragraph_format.space_after = Pt(6)
    except:
        name_style = styles['Heading 1']
    
    # Create section heading style
    try:
        section_style = styles.add_style('Resume Section', WD_STYLE_TYPE.PARAGRAPH)
        section_style.font.name = 'Calibri'
        section_style.font.size = Pt(12)
        section_style.font.bold = True
        section_style.paragraph_format.space_before = Pt(12)
        section_style.paragraph_format.space_after = Pt(6)
        
        # Add bottom border
        p_border = OxmlElement('w:pBdr')
        bottom_border = OxmlElement('w:bottom')
        bottom_border.set(qn('w:val'), 'single')
        bottom_border.set(qn('w:sz'), '6')
        bottom_border.set(qn('w:space'), '1')
        bottom_border.set(qn('w:color'), '366092')
        p_border.append(bottom_border)
        section_style._element.get_or_add_pPr().append(p_border)
    except:
        section_style = styles['Heading 2']
    
    # Create body text style
    try:
        body_style = styles.add_style('Resume Body', WD_STYLE_TYPE.PARAGRAPH)
        body_style.font.name = 'Calibri'
        body_style.font.size = Pt(11)
        body_style.paragraph_format.space_after = Pt(6)
        body_style.paragraph_format.line_spacing = 1.15
    except:
        body_style = styles['Normal']

def format_resume_content(doc, content, applicant_name):
    """Format and add resume content to the document"""
    
    lines = content.split('\n')
    current_section = None
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        # Detect if this is a section header
        if is_section_header(line):
            # Add section header
            if current_section:  # Add space before new section (except first)
                doc.add_paragraph()
            
            section_para = doc.add_paragraph(line)
            try:
                section_para.style = 'Resume Section'
            except:
                section_para.style = 'Heading 2'
            current_section = line
            
        elif is_name_line(line, applicant_name):
            # Format as name/title
            name_para = doc.add_paragraph(line)
            try:
                name_para.style = 'Resume Name'
            except:
                name_para.style = 'Heading 1'
                name_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        elif line.startswith('•') or line.startswith('-') or line.startswith('*'):
            # Format as bullet point
            bullet_para = doc.add_paragraph(line[1:].strip())
            try:
                bullet_para.style = 'Resume Body'
            except:
                bullet_para.style = 'Normal'
            bullet_para.style.paragraph_format.left_indent = Inches(0.25)
            
        else:
            # Regular paragraph
            para = doc.add_paragraph(line)
            try:
                para.style = 'Resume Body'
            except:
                para.style = 'Normal'

def is_section_header(line):
    """Determine if a line is a section header"""
    section_keywords = [
        'summary', 'objective', 'experience', 'education', 'skills', 
        'projects', 'certifications', 'achievements', 'awards',
        'professional summary', 'work experience', 'employment history',
        'technical skills', 'core competencies', 'qualifications',
        'professional experience', 'career summary', 'background'
    ]
    
    line_lower = line.lower().strip()
    
    # Check if line is all caps (common for headers)
    if line.isupper() and len(line) > 3:
        return True
    
    # Check if line contains section keywords
    for keyword in section_keywords:
        if keyword in line_lower:
            return True
    
    # Check if line ends with colon
    if line.endswith(':'):
        return True
    
    return False

def is_name_line(line, applicant_name):
    """Determine if a line contains the applicant's name"""
    if not applicant_name:
        return False
    
    name_parts = applicant_name.lower().split()
    line_lower = line.lower()
    
    # Check if any part of the name is in the line
    for part in name_parts:
        if len(part) > 2 and part in line_lower:
            return True
    
    return False

def save_document(doc, filename):
    """Save document to the uploads folder"""
    upload_folder = os.path.join(current_app.root_path, 'uploads')
    if not os.path.exists(upload_folder):
        os.makedirs(upload_folder)
    
    file_path = os.path.join(upload_folder, filename)
    doc.save(file_path)
    return file_path

def create_document_buffer(doc):
    """Create a BytesIO buffer containing the document"""
    buffer = io.BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer