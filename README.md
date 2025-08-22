# AI Resume Generator Pro

A sophisticated AI-powered resume generator that creates professional, tailored resumes with advanced customization options and Word document export capabilities.

## 🚀 New Features

### Advanced Resume Customization
- **Resume Types**: Choose from 4 professional resume formats:
  - **Chronological**: Traditional format listing work experience in reverse chronological order
  - **Functional**: Skills-focused format ideal for career changers or employment gaps
  - **Combination**: Balanced approach combining chronological and functional elements
  - **Targeted**: Specifically customized for particular job applications

### Industry-Specific Optimization
- **Job Categories**: 6 major industry categories with 60+ subcategories:
  - Technology (Software Development, Data Science, Cybersecurity, etc.)
  - Business (Management, Marketing, Sales, Consulting, etc.)
  - Healthcare (Nursing, Medical Practice, Healthcare IT, etc.)
  - Education (Teaching, Administration, Curriculum Development, etc.)
  - Creative (Graphic Design, Content Writing, UX Design, etc.)
  - Engineering (Software, Mechanical, Electrical, Civil, etc.)

### Job Description Integration
- **File Upload Support**: Upload JD files in multiple formats (TXT, PDF, DOC, DOCX)
- **Drag & Drop Interface**: Intuitive file upload with drag-and-drop functionality
- **AI-Powered Matching**: Automatically tailors resume content to match job requirements
- **Smart Content Analysis**: Extracts key requirements and adjusts resume accordingly

### Professional Document Export
- **Word Document Generation**: Create professionally formatted .docx files
- **Custom Templates**: Stylish resume layouts with proper formatting
- **Instant Download**: One-click download of generated Word documents
- **Copy to Clipboard**: Easy text copying for quick edits

### Enhanced User Experience
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Modern UI**: Clean, professional interface with smooth animations
- **Real-time Validation**: Instant feedback on form inputs and file uploads
- **Progress Indicators**: Loading states and status updates throughout the process

## 🛠 Technical Stack

- **Backend**: Flask 2.0.1
- **AI Integration**: OpenAI GPT-3.5-turbo
- **Document Processing**: python-docx, PyPDF2, docx2txt
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **File Handling**: Werkzeug secure file uploads
- **Configuration**: python-dotenv for environment management

## 📦 Installation

### Prerequisites
- Python 3.7 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd resume_generator
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   ```bash
   # Copy the example file
   copy .env.example .env
   
   # Edit .env and add your OpenAI API key
   OPENAI_API_KEY=your_actual_openai_api_key_here
   SECRET_KEY=your_secure_secret_key_here
   ```

4. **Run the application**
   ```bash
   python run.py
   ```

5. **Access the application**
   Open your browser and navigate to `http://127.0.0.1:5000`

## 🎯 How to Use

### Basic Resume Generation
1. **Enter Personal Information**: Fill in your full name
2. **Select Resume Configuration**:
   - Choose your preferred resume type
   - Select your target job category
   - Optionally specify a job subcategory
3. **Upload Job Description** (Optional):
   - Upload a JD file or paste the text
   - AI will analyze requirements for better matching
4. **Provide Professional Information**:
   - Enter your work experience with achievements
   - List your educational background
   - Specify relevant skills and competencies
5. **Generate Resume**: Click \"Generate AI Resume\"
6. **Download**: Get your professional Word document

### Advanced Features

#### Resume Type Selection
- **Chronological**: Best for consistent career progression
- **Functional**: Ideal for career changers or skill-focused roles
- **Combination**: Perfect for experienced professionals
- **Targeted**: Optimized for specific job applications

#### Job Description Matching
- Upload files up to 5MB in size
- Supported formats: TXT, PDF, DOC, DOCX
- AI analyzes job requirements and tailors content
- Highlights relevant skills and experience

#### Professional Word Export
- Formatted with professional styles
- Proper margins and typography
- Section headers with visual styling
- Ready for submission or further customization

## 📁 Project Structure

```
resume_generator/
├── app/
│   ├── static/
│   │   └── style.css              # Enhanced CSS with modern styling
│   ├── templates/
│   │   ├── base.html              # Base template
│   │   └── index.html             # Main form with advanced features
│   ├── __init__.py                # Flask app initialization
│   ├── routes.py                  # Enhanced routes with new endpoints
│   ├── utils.py                   # Resume types and job categories
│   ├── file_handler.py            # File upload and text extraction
│   └── word_generator.py          # Word document creation
├── uploads/                       # Temporary file storage (auto-created)
├── config.py                      # Enhanced configuration
├── requirements.txt               # Updated dependencies
├── run.py                         # Application entry point
├── test_features.py              # Feature testing script
└── .env.example                  # Environment variables template
```

## 🧪 Testing

Run the feature test script to verify all components:

```bash
python test_features.py
```

This will test:
- Resume type functionality
- Job category and subcategory systems
- Prompt generation capabilities
- Word document creation

## 🔧 Configuration

### Environment Variables
- `OPENAI_API_KEY`: Your OpenAI API key (required)
- `SECRET_KEY`: Flask secret key for session security
- `MAX_CONTENT_LENGTH`: Maximum file upload size (default: 16MB)

### Customization Options
- Modify resume types in `app/utils.py`
- Add new job categories and subcategories
- Customize Word document templates in `app/word_generator.py`
- Adjust AI prompts for different output styles

## 🚨 Important Notes

- **API Costs**: Each resume generation uses OpenAI API credits
- **File Security**: Uploaded files are temporarily stored and automatically cleaned up
- **Rate Limits**: Respect OpenAI API rate limits for your plan
- **Privacy**: No resume data is permanently stored on the server

## 🆕 What's New

This enhanced version includes:
- ✅ 4 professional resume types
- ✅ 6 job categories with 60+ subcategories
- ✅ File upload with drag & drop
- ✅ AI-powered job description matching
- ✅ Professional Word document export
- ✅ Modern, responsive UI design
- ✅ Enhanced error handling and validation
- ✅ Real-time form interactions
- ✅ Copy to clipboard functionality
- ✅ Comprehensive testing suite

## 🤝 Contributing

To contribute to this project:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run the test suite
5. Submit a pull request

## 📄 License

This project is open source. Please check the license file for details.

---

**Ready to create your perfect resume? Start the application and experience the power of AI-driven resume generation!** 🎯