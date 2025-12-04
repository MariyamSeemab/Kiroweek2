# Requirements Document

## Introduction

The Auto Study File Organizer is an automated system designed to eliminate the manual effort of organizing study materials. The system analyzes file content, classifies documents by subject, and automatically organizes them into appropriate folders through a web-based interface running on localhost.

## Glossary

- **System**: The Auto Study File Organizer application
- **User**: A student or individual organizing study materials
- **Study File**: A PDF or text document containing educational content
- **Subject**: An academic category (Math, Science, History, IoT, English)
- **Classification**: The process of determining which subject a file belongs to
- **Web Interface**: The Flask-based web application accessible via browser
- **Organized Folder**: A subject-specific directory where classified files are stored

## Requirements

### Requirement 1

**User Story:** As a user, I want to upload study files through a web interface, so that I can easily submit files for automatic organization without using command-line tools.

#### Acceptance Criteria

1. WHEN the user navigates to the home page THEN the System SHALL display a file upload interface
2. WHEN the user selects a PDF or text file THEN the System SHALL accept the file for processing
3. WHEN the user submits the upload form THEN the System SHALL save the file to a temporary storage location
4. WHEN an invalid file type is uploaded THEN the System SHALL reject the file and display an error message
5. WHEN the upload completes successfully THEN the System SHALL proceed to content analysis

### Requirement 2

**User Story:** As a user, I want the system to automatically detect the subject of my study files, so that I don't have to manually categorize each document.

#### Acceptance Criteria

1. WHEN a PDF file is uploaded THEN the System SHALL extract text content from the PDF
2. WHEN a text file is uploaded THEN the System SHALL read the text content directly
3. WHEN text content is extracted THEN the System SHALL classify the content into one of five subjects (Math, Science, History, IoT, English)
4. WHEN the content cannot be classified with confidence THEN the System SHALL assign the file to an "Uncategorized" folder
5. WHEN classification completes THEN the System SHALL return the detected subject name

### Requirement 3

**User Story:** As a user, I want files to be automatically renamed and moved to subject-specific folders, so that my study materials are organized without manual intervention.

#### Acceptance Criteria

1. WHEN a subject is detected THEN the System SHALL generate a descriptive filename based on the original name and subject
2. WHEN a new filename is generated THEN the System SHALL ensure the filename is filesystem-safe
3. WHEN a subject folder does not exist THEN the System SHALL create the folder in the organized files directory
4. WHEN the file is ready to move THEN the System SHALL transfer the file from temporary storage to the subject folder
5. WHEN the file move completes THEN the System SHALL remove the file from temporary storage

### Requirement 4

**User Story:** As a user, I want to see the results of the organization process, so that I know where my files were moved and can verify the classification.

#### Acceptance Criteria

1. WHEN file organization completes THEN the System SHALL display the detected subject
2. WHEN displaying results THEN the System SHALL show the new file path
3. WHEN displaying results THEN the System SHALL show the original filename
4. WHEN viewing results THEN the System SHALL provide a button to return to the upload page
5. WHEN an error occurs during processing THEN the System SHALL display a clear error message

### Requirement 5

**User Story:** As a user, I want the system to run on my local machine, so that my study files remain private and I don't need internet connectivity.

#### Acceptance Criteria

1. WHEN the application starts THEN the System SHALL run a Flask web server on localhost
2. WHEN the server starts THEN the System SHALL listen on port 5000
3. WHEN the user accesses http://127.0.0.1:5000 THEN the System SHALL serve the web interface
4. WHEN processing files THEN the System SHALL perform all operations locally without external API calls
5. WHEN the server is running THEN the System SHALL handle multiple sequential file uploads

### Requirement 6

**User Story:** As a user, I want the classification to be accurate and fast, so that I can organize large numbers of files efficiently.

#### Acceptance Criteria

1. WHEN classifying text content THEN the System SHALL use a machine learning classifier trained on subject-specific vocabulary
2. WHEN training the classifier THEN the System SHALL use predefined text samples for each of the five subjects
3. WHEN processing a file THEN the System SHALL complete classification within 5 seconds for files under 10MB
4. WHEN the classifier is initialized THEN the System SHALL load the trained model without requiring external training data
5. WHEN classifying content THEN the System SHALL use TF-IDF vectorization and Naive Bayes algorithm

### Requirement 7

**User Story:** As a user, I want the system to handle errors gracefully, so that one problematic file doesn't crash the entire application.

#### Acceptance Criteria

1. WHEN a PDF cannot be read THEN the System SHALL log the error and notify the user
2. WHEN text extraction fails THEN the System SHALL attempt to classify using the filename
3. WHEN file system operations fail THEN the System SHALL display an error message and maintain application stability
4. WHEN an unexpected error occurs THEN the System SHALL log the error details for debugging
5. WHEN recovering from an error THEN the System SHALL allow the user to upload another file

### Requirement 8

**User Story:** As a user, I want a clean and simple interface, so that I can focus on uploading files without distractions.

#### Acceptance Criteria

1. WHEN the interface loads THEN the System SHALL display a minimalist design with clear upload controls
2. WHEN displaying the upload form THEN the System SHALL show only essential elements (file selector and submit button)
3. WHEN showing results THEN the System SHALL present information in an easy-to-read format
4. WHEN styling the interface THEN the System SHALL use consistent colors and spacing
5. WHEN the user interacts with buttons THEN the System SHALL provide visual feedback
