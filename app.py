# Flask application - Edu Buddy: Smart Study File Organizer
from flask import Flask, render_template, request, redirect, url_for
import os
from werkzeug.utils import secure_filename
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)

# Configuration
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['SORTED_FOLDER'] = 'sorted_files'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'pdf', 'txt'}

# Ensure required directories exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['SORTED_FOLDER'], exist_ok=True)



@app.route('/')
def index():
    """Render the upload interface."""
    return render_template('index.html')



def allowed_file(filename):
    """
    Check if the file has an allowed extension.
    
    Args:
        filename: Name of the file
        
    Returns:
        True if file extension is allowed, False otherwise
    """
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']



@app.route('/upload', methods=['POST'])
def upload():
    """
    Handle file upload and organization workflow.
    
    Process:
    1. Validate and save uploaded file
    2. Extract text content
    3. Classify content to determine subject
    4. Generate new filename
    5. Move file to subject folder
    6. Display results
    """
    try:
        # Check if file was uploaded
        if 'file' not in request.files:
            logger.error("No file part in request")
            return "Error: No file uploaded", 400
        
        file = request.files['file']
        
        # Check if filename is empty
        if file.filename == '':
            logger.error("Empty filename")
            return "Error: No file selected", 400
        
        # Validate file type
        if not allowed_file(file.filename):
            logger.error(f"Invalid file type: {file.filename}")
            return "Error: Invalid file type. Please upload PDF or TXT files only.", 400
        
        # Save file to temporary storage
        original_filename = secure_filename(file.filename)
        temp_path = os.path.join(app.config['UPLOAD_FOLDER'], original_filename)
        file.save(temp_path)
        logger.info(f"File saved to temporary storage: {temp_path}")
        
        # Import modules (after Flask app is configured)
        import classifier
        import file_manager
        
        # Extract text content based on file type
        file_extension = original_filename.rsplit('.', 1)[1].lower()
        
        if file_extension == 'pdf':
            text_content = classifier.extract_text_from_pdf(temp_path)
        elif file_extension == 'txt':
            text_content = classifier.extract_text_from_txt(temp_path)
        else:
            text_content = ""
        
        logger.info(f"Extracted {len(text_content)} characters from file")
        
        # Classify content to determine subject
        if text_content:
            subject = classifier.classify_text(text_content)
        else:
            # Fallback to filename-based classification
            logger.info("No text content, using filename-based classification")
            subject = classifier.classify_by_filename(original_filename)
        
        logger.info(f"Subject detected: {subject}")
        
        # Generate new filename with subject prefix
        new_filename = file_manager.generate_new_filename(original_filename, subject)
        
        # Create subject folder if it doesn't exist
        subject_folder = file_manager.create_subject_folder(
            subject, 
            app.config['SORTED_FOLDER']
        )
        
        # Move file to subject folder
        final_path = file_manager.move_file(temp_path, subject_folder, new_filename)
        
        logger.info(f"File organized successfully: {final_path}")
        
        # Render results page
        return render_template(
            'result.html',
            subject=subject,
            original_filename=original_filename,
            file_path=final_path
        )
    
    except Exception as e:
        logger.error(f"Error during file processing: {e}", exc_info=True)
        return f"Error: An unexpected error occurred while processing your file. Please try again.", 500



@app.errorhandler(413)
def file_too_large(e):
    """Handle file size exceeded error."""
    logger.error("File size exceeded maximum limit")
    return "Error: File is too large. Maximum file size is 16MB.", 413


@app.errorhandler(500)
def internal_error(e):
    """Handle internal server errors."""
    logger.error(f"Internal server error: {e}")
    return "Error: An internal error occurred. Please try again later.", 500


if __name__ == '__main__':
    logger.info("Starting Edu Buddy on http://127.0.0.1:5000")
    app.run(host='127.0.0.1', port=5000, debug=True)
