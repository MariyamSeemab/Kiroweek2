# Implementation Plan

- [x] 1. Set up project structure and dependencies



  - Create directory structure (templates/, static/, uploads/, sorted_files/, tests/)
  - Create requirements.txt with Flask, scikit-learn, PyPDF2, pytest, hypothesis
  - Create empty Python files: app.py, classifier.py, file_manager.py
  - _Requirements: 5.1, 5.2_

- [x] 2. Implement file manager module



  - _Requirements: 3.1, 3.2, 3.3, 3.4, 3.5_


- [x] 2.1 Create filename sanitization function

  - Implement sanitize_filename() to remove unsafe characters
  - Implement generate_new_filename() to create subject-prefixed names
  - _Requirements: 3.1, 3.2_

- [ ]* 2.2 Write property test for filename sanitization
  - **Property 5: Filename sanitization**
  - **Validates: Requirements 3.2**

- [x] 2.3 Create folder management functions


  - Implement create_subject_folder() with idempotent folder creation
  - Handle all five subjects plus Uncategorized
  - _Requirements: 3.3_

- [ ]* 2.4 Write property test for folder creation
  - **Property 6: Subject folder creation idempotence**
  - **Validates: Requirements 3.3**

- [x] 2.5 Implement file move operations


  - Implement move_file() to transfer files from temp to organized folders
  - Implement cleanup_temp_file() to remove files from temporary storage
  - _Requirements: 3.4, 3.5_

- [ ]* 2.6 Write property test for file move operations
  - **Property 7: File move completeness**
  - **Validates: Requirements 3.4, 3.5**


- [x] 3. Implement text classifier module


  - _Requirements: 2.1, 2.2, 2.3, 2.5, 6.1, 6.2, 6.4_



- [x] 3.1 Create text extraction functions

  - Implement extract_text_from_pdf() using PyPDF2
  - Implement extract_text_from_txt() for text files
  - Handle errors gracefully and return empty string on failure
  - _Requirements: 2.1, 2.2, 7.1_

- [-]* 3.2 Write property test for text extraction

  - **Property 3: Text extraction completeness**
  - **Validates: Requirements 2.1, 2.2**

- [x] 3.3 Create training data and classifier

  - Define training samples for Math, Science, History, IoT, English
  - Implement train_classifier() using TF-IDF and Naive Bayes
  - Initialize classifier on module load
  - _Requirements: 6.1, 6.2, 6.4_




- [ ] 3.4 Implement classification function
  - Implement classify_text() to predict subject from text
  - Return "Uncategorized" for low-confidence predictions
  - Implement filename-based fallback classification
  - _Requirements: 2.3, 2.4, 2.5, 7.2_

- [ ]* 3.5 Write property test for classification output
  - **Property 4: Classification output validity**
  - **Validates: Requirements 2.3, 2.5**

- [ ]* 3.6 Write property test for filename fallback
  - **Property 12: Filename fallback classification**



  - **Validates: Requirements 7.2**



- [ ]* 3.7 Write property test for classification performance
  - **Property 10: Classification performance**
  - **Validates: Requirements 6.3**



- [ ] 4. Create web interface templates and styling
  - _Requirements: 1.1, 4.1, 4.2, 4.3, 4.4, 8.2_

- [ ] 4.1 Create upload interface (index.html)
  - Create HTML form with file input accepting .pdf and .txt


  - Add submit button
  - Include simple instructions
  - _Requirements: 1.1, 8.2_



- [x] 4.2 Create results page (result.html)

  - Display detected subject

  - Show original filename
  - Show new file path
  - Add "Upload Another File" button linking back to home
  - _Requirements: 4.1, 4.2, 4.3, 4.4_



- [x] 4.3 Create CSS styling (style.css)


  - Implement clean, minimalist design
  - Center layout with consistent spacing
  - Style buttons with hover effects
  - Ensure responsive typography
  - _Requirements: 8.1, 8.4, 8.5_

- [ ] 5. Implement Flask application
  - _Requirements: 1.2, 1.3, 1.4, 1.5, 4.5, 5.1, 5.2, 5.3, 5.5_



- [ ] 5.1 Set up Flask app configuration
  - Initialize Flask app
  - Configure upload folder and allowed extensions
  - Set max file size
  - Configure server to run on localhost:5000
  - _Requirements: 5.1, 5.2, 5.3_

- [ ] 5.2 Implement home route
  - Create GET / route to serve index.html
  - _Requirements: 1.1, 5.3_

- [ ] 5.3 Implement file validation
  - Create allowed_file() function to check extensions


  - Validate file type before processing
  - _Requirements: 1.2, 1.4_

- [ ]* 5.4 Write property test for file validation
  - **Property 1: Valid file acceptance**
  - **Validates: Requirements 1.2, 1.3**
  - **Property 2: Invalid file rejection**
  - **Validates: Requirements 1.4**

- [ ] 5.5 Implement upload route workflow
  - Create POST /upload route
  - Save uploaded file to temporary storage
  - Extract text content using classifier module
  - Classify text to determine subject
  - Generate new filename using file manager
  - Move file to subject folder using file manager


  - Clean up temporary file
  - Render result.html with organization details

  - _Requirements: 1.3, 1.5, 4.1, 4.2, 4.3_


- [ ]* 5.6 Write property test for results completeness
  - **Property 8: Results completeness**
  - **Validates: Requirements 4.1, 4.2, 4.3**

- [ ] 5.7 Implement error handling
  - Add try-except blocks around file operations

  - Log all errors with full context
  - Display user-friendly error messages
  - Ensure app remains functional after errors
  - _Requirements: 4.5, 7.1, 7.3, 7.4, 7.5_

- [x]* 5.8 Write property test for error recovery



  - **Property 11: Error recovery**
  - **Validates: Requirements 7.1, 7.3, 7.4, 7.5**

- [ ]* 5.9 Write property test for sequential uploads
  - **Property 9: Sequential upload handling**
  - **Validates: Requirements 5.5**

- [ ]* 5.10 Write property test for local operation
  - **Property 13: Local operation**
  - **Validates: Requirements 5.4**

- [ ] 6. Create documentation and setup instructions
  - _Requirements: All_

- [ ] 6.1 Write README.md
  - Add problem statement and project overview
  - Document features and architecture
  - Include installation instructions (pip install -r requirements.txt)
  - Add usage instructions (python app.py, navigate to http://127.0.0.1:5000)
  - Document project structure
  - Add troubleshooting section
  - Include placeholders for screenshots
  - _Requirements: All_

- [ ] 6.2 Create requirements.txt
  - List Flask>=3.0.0
  - List scikit-learn>=1.3.0
  - List PyPDF2>=3.0.0
  - List pytest>=7.0.0
  - List hypothesis>=6.0.0
  - _Requirements: 5.1_

- [ ] 7. Final checkpoint - Ensure all tests pass
  - Run all unit tests
  - Run all property-based tests
  - Verify test coverage meets 80% minimum
  - Test complete workflow manually with sample files
  - Ensure all tests pass, ask the user if questions arise
