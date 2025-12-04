# Design Document

## Overview

The Auto Study File Organizer is a Flask-based web application that automates the classification and organization of study materials. The system uses machine learning (TF-IDF + Naive Bayes) to analyze document content and automatically sort files into subject-specific folders. The application runs entirely on localhost, ensuring privacy and offline functionality.

## Architecture

The system follows a three-tier architecture:

1. **Presentation Layer**: HTML/CSS web interface for file upload and results display
2. **Application Layer**: Flask backend handling HTTP requests, file processing, and workflow orchestration
3. **Business Logic Layer**: Text classification and file management modules

### Component Diagram

```mermaid
graph TB
    User[User Browser]
    Flask[Flask App - app.py]
    Classifier[Text Classifier - classifier.py]
    FileManager[File Manager - file_manager.py]
    TempStorage[(Temporary Storage)]
    OrgStorage[(Organized Files)]
    
    User -->|Upload File| Flask
    Flask -->|Save| TempStorage
    Flask -->|Extract & Classify| Classifier
    Classifier -->|Subject| Flask
    Flask -->|Organize| FileManager
    FileManager -->|Move| OrgStorage
    Flask -->|Results| User
```

## Components and Interfaces

### 1. Flask Application (app.py)

**Responsibilities:**
- Serve web interface
- Handle file uploads
- Orchestrate classification and organization workflow
- Manage HTTP routing and responses

**Routes:**
- `GET /` - Serve upload interface (index.html)
- `POST /upload` - Handle file upload and processing
- `GET /result` - Display organization results

**Key Functions:**
```python
def index() -> str
    # Render upload page
    
def upload() -> str
    # Handle file upload
    # Save to temporary storage
    # Extract text content
    # Classify content
    # Organize file
    # Render results page
    
def allowed_file(filename: str) -> bool
    # Validate file extension
```

### 2. Text Classifier (classifier.py)

**Responsibilities:**
- Extract text from PDF and text files
- Train ML classifier on predefined subject samples
- Classify document content into subjects

**Key Functions:**
```python
def extract_text_from_pdf(file_path: str) -> str
    # Extract text from PDF using PyPDF2
    # Return extracted text or empty string on error
    
def extract_text_from_txt(file_path: str) -> str
    # Read text file content
    # Return text content
    
def train_classifier() -> tuple[TfidfVectorizer, MultinomialNB]
    # Create training samples for 5 subjects
    # Train TF-IDF vectorizer
    # Train Naive Bayes classifier
    # Return trained models
    
def classify_text(text: str, vectorizer, classifier) -> str
    # Vectorize input text
    # Predict subject
    # Return subject name or "Uncategorized"
```

**Training Data Structure:**
- Math: Keywords like "equation", "theorem", "calculus", "algebra", "geometry"
- Science: Keywords like "experiment", "hypothesis", "molecule", "physics", "chemistry"
- History: Keywords like "century", "war", "civilization", "empire", "revolution"
- IoT: Keywords like "sensor", "arduino", "raspberry pi", "mqtt", "embedded"
- English: Keywords like "literature", "grammar", "essay", "poetry", "novel"

### 3. File Manager (file_manager.py)

**Responsibilities:**
- Generate safe filenames
- Create subject folders
- Move files to organized locations
- Clean up temporary storage

**Key Functions:**
```python
def sanitize_filename(filename: str) -> str
    # Remove unsafe characters
    # Return filesystem-safe filename
    
def generate_new_filename(original_name: str, subject: str) -> str
    # Create descriptive filename with subject prefix
    # Preserve file extension
    # Return new filename
    
def create_subject_folder(subject: str, base_path: str) -> str
    # Create folder if it doesn't exist
    # Return folder path
    
def move_file(source_path: str, destination_folder: str, new_filename: str) -> str
    # Move file from temp to organized folder
    # Return final file path
    
def cleanup_temp_file(file_path: str) -> None
    # Remove file from temporary storage
```

### 4. Web Interface

**index.html:**
- File upload form with accept=".pdf,.txt"
- Submit button
- Simple instructions

**result.html:**
- Display detected subject
- Show original filename
- Show new file path
- "Upload Another File" button

**style.css:**
- Clean, minimalist design
- Centered layout
- Responsive button styling
- Clear typography

## Data Models

### File Upload Data
```python
{
    'filename': str,          # Original filename
    'file_path': str,         # Temporary storage path
    'content_type': str       # MIME type
}
```

### Classification Result
```python
{
    'subject': str,           # Detected subject name
    'confidence': float,      # Classification confidence (0-1)
    'original_filename': str, # Original file name
    'new_filename': str,      # Generated filename
    'file_path': str          # Final organized path
}
```

### Subject Categories
```python
SUBJECTS = ['Math', 'Science', 'History', 'IoT', 'English', 'Uncategorized']
```

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*


### Property 1: Valid file acceptance
*For any* valid PDF or text file, when uploaded through the interface, the system should accept the file and save it to temporary storage.
**Validates: Requirements 1.2, 1.3**

### Property 2: Invalid file rejection
*For any* file with an invalid extension (not .pdf or .txt), when uploaded, the system should reject the file and display an error message.
**Validates: Requirements 1.4**

### Property 3: Text extraction completeness
*For any* uploaded file (PDF or text), the system should successfully extract text content or return an empty string without crashing.
**Validates: Requirements 2.1, 2.2**

### Property 4: Classification output validity
*For any* extracted text content, the classification result should be one of the valid subjects (Math, Science, History, IoT, English, Uncategorized).
**Validates: Requirements 2.3, 2.5**

### Property 5: Filename sanitization
*For any* generated filename, all characters should be filesystem-safe (no special characters like /, \, :, *, ?, ", <, >, |).
**Validates: Requirements 3.2**

### Property 6: Subject folder creation idempotence
*For any* subject name, creating the subject folder multiple times should succeed without errors, and the folder should exist after creation.
**Validates: Requirements 3.3**

### Property 7: File move completeness
*For any* file moved from temporary storage to a subject folder, the file should exist in the destination folder and should not exist in the temporary storage location.
**Validates: Requirements 3.4, 3.5**

### Property 8: Results completeness
*For any* successful file organization, the results page should contain the detected subject, the new file path, and the original filename.
**Validates: Requirements 4.1, 4.2, 4.3**

### Property 9: Sequential upload handling
*For any* sequence of file uploads, each upload should be processed independently and successfully without interference from previous uploads.
**Validates: Requirements 5.5**

### Property 10: Classification performance
*For any* file under 10MB, the classification process should complete within 5 seconds.
**Validates: Requirements 6.3**

### Property 11: Error recovery
*For any* error during file processing, the system should display an error message, log the error, and remain functional for subsequent uploads.
**Validates: Requirements 7.1, 7.3, 7.4, 7.5**

### Property 12: Filename fallback classification
*For any* file where text extraction fails, the system should attempt classification using the filename instead.
**Validates: Requirements 7.2**

### Property 13: Local operation
*For any* file processing operation, the system should complete without making external network requests.
**Validates: Requirements 5.4**

## Error Handling

### Error Categories

1. **File Upload Errors**
   - Invalid file type
   - File too large
   - Upload interrupted
   - Response: Display user-friendly error message, maintain upload form

2. **Text Extraction Errors**
   - Corrupted PDF
   - Unreadable encoding
   - Empty file
   - Response: Log error, attempt filename-based classification, notify user

3. **Classification Errors**
   - Insufficient text content
   - Ambiguous content
   - Response: Assign to "Uncategorized" folder, log confidence score

4. **File System Errors**
   - Permission denied
   - Disk full
   - Path too long
   - Response: Display error message, preserve original file, log details

5. **Application Errors**
   - Classifier initialization failure
   - Template rendering error
   - Response: Log stack trace, display generic error page, maintain server stability

### Error Handling Strategy

- All errors should be caught and logged with full context
- User-facing error messages should be clear and actionable
- The application should never crash due to a single file processing error
- Temporary files should be cleaned up even when errors occur
- Error states should not prevent subsequent file uploads

## Testing Strategy

### Unit Testing

The system will use pytest for unit testing with the following focus areas:

1. **Classifier Module Tests**
   - Test text extraction from valid PDFs
   - Test text extraction from text files
   - Test classification with known subject-specific text
   - Test handling of empty or corrupted files

2. **File Manager Module Tests**
   - Test filename sanitization with various special characters
   - Test folder creation and path handling
   - Test file move operations
   - Test cleanup of temporary files

3. **Flask Route Tests**
   - Test GET / returns upload page
   - Test POST /upload with valid files
   - Test POST /upload with invalid files
   - Test error handling in routes

### Property-Based Testing

The system will use Hypothesis for property-based testing. Each property-based test will run a minimum of 100 iterations to ensure robust validation across diverse inputs.

Each property-based test must be tagged with a comment explicitly referencing the correctness property from this design document using the format: `# Feature: auto-study-organizer, Property {number}: {property_text}`

Property-based tests will focus on:

1. **File Upload Properties**
   - Generate random valid/invalid filenames
   - Test acceptance/rejection behavior

2. **Text Classification Properties**
   - Generate random text content
   - Verify output is always a valid subject

3. **Filename Sanitization Properties**
   - Generate filenames with random special characters
   - Verify all outputs are filesystem-safe

4. **File Operations Properties**
   - Generate random file paths and subjects
   - Verify move operations maintain file integrity

5. **Error Handling Properties**
   - Generate various error conditions
   - Verify system remains stable and functional

### Integration Testing

- Test complete workflow from upload to organization
- Test multiple sequential uploads
- Test error recovery scenarios
- Test with real PDF and text files

### Testing Framework Configuration

- **Unit Testing**: pytest with pytest-flask
- **Property-Based Testing**: Hypothesis
- **Coverage Target**: 80% code coverage minimum
- **Test Execution**: All tests must pass before deployment

## Implementation Notes

### Technology Stack

- **Backend**: Flask 3.0+
- **ML Library**: scikit-learn 1.3+
- **PDF Processing**: PyPDF2 3.0+
- **Testing**: pytest, Hypothesis
- **Python Version**: 3.8+

### File Structure

```
auto-study-organizer/
├── app.py                  # Flask application
├── classifier.py           # ML classifier
├── file_manager.py         # File operations
├── templates/
│   ├── index.html         # Upload interface
│   └── result.html        # Results display
├── static/
│   └── style.css          # Styling
├── uploads/               # Temporary storage
├── sorted_files/          # Organized files
│   ├── Math/
│   ├── Science/
│   ├── History/
│   ├── IoT/
│   ├── English/
│   └── Uncategorized/
├── tests/
│   ├── test_classifier.py
│   ├── test_file_manager.py
│   └── test_app.py
├── requirements.txt       # Dependencies
└── README.md             # Documentation
```

### Configuration

- Upload folder: `./uploads`
- Organized files folder: `./sorted_files`
- Allowed extensions: `.pdf`, `.txt`
- Max file size: 16MB (Flask default)
- Server host: `127.0.0.1`
- Server port: `5000`

### Security Considerations

- Validate all file uploads
- Sanitize all filenames
- Limit file size to prevent DoS
- Run on localhost only (no external access)
- No execution of uploaded file content
- Use secure file handling (werkzeug.utils.secure_filename)

### Performance Considerations

- Lazy load classifier (initialize on first use)
- Cache trained model in memory
- Stream large PDF files during text extraction
- Async file operations not required (single-user localhost app)
- Clean up temporary files immediately after processing

## Future Enhancements

- Support for additional file types (DOCX, PPTX)
- Batch upload and processing
- Custom subject categories
- Confidence score display
- File preview before organization
- Undo/move file functionality
- Search within organized files
- Statistics dashboard
