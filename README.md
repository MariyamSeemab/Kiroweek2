# 📚 Edu Buddy - Smart Study File Organizer

**Lazy automation for the win!** Stop wasting time manually organizing your study files. Edu Buddy automatically detects subjects and organizes your PDFs and text files into neat folders.

## 🧩 Problem Statement

As a student, I waste too much time organizing study materials:
- Opening each file to check the subject
- Renaming files properly
- Moving files to the correct folders
- Sorting through mixed downloads

This repetitive task is boring and time-consuming - perfect for automation!

## ✨ Features

- 🤖 **Automatic Subject Detection** - Uses ML (TF-IDF + Naive Bayes) to classify files
- 📁 **Smart Organization** - Automatically moves files to subject-specific folders
- 🎯 **5 Subject Categories** - Math, Science, History, IoT, English
- 🌐 **Web Interface** - Simple, clean upload interface
- 🔒 **100% Local** - Runs on localhost, your files stay private
- ⚡ **Fast Processing** - Classifies files in seconds
- 🎨 **Beautiful UI** - Clean, minimalist design with purple gradient theme

## 🏗️ Project Structure

```
auto-study-organizer/
├── app.py                  # Flask backend
├── classifier.py           # ML text classifier
├── file_manager.py         # File operations
├── requirements.txt        # Python dependencies
├── templates/
│   ├── index.html         # Upload interface
│   └── result.html        # Results page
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
└── tests/                 # Test files
```

## 🚀 How It Works

1. **Upload** - Select a PDF or text file through the web interface
2. **Extract** - Edu Buddy reads the file content
3. **Classify** - ML algorithm detects the subject based on keywords and content
4. **Organize** - File is renamed and moved to the appropriate subject folder
5. **Done!** - See the results and upload another file

### Technology Stack

- **Backend**: Flask (Python web framework)
- **ML**: scikit-learn (TF-IDF + Naive Bayes classifier)
- **PDF Processing**: PyPDF2
- **Frontend**: HTML, CSS, JavaScript

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or download this repository**

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

   This will install:
   - Flask (web framework)
   - scikit-learn (machine learning)
   - PyPDF2 (PDF text extraction)
   - pytest (testing framework)
   - hypothesis (property-based testing)

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open in browser**
   ```
   http://127.0.0.1:5000
   ```

## 💻 Usage

1. Start the server with `python app.py`
2. Open your browser to `http://127.0.0.1:5000`
3. Click "Choose a file..." and select a PDF or TXT file
4. Click "Organize My File" ✨
5. See the detected subject and new file location
6. Check the `sorted_files/` folder to see your organized files!

## 🎯 Supported Subjects

- **Math** - Algebra, calculus, geometry, statistics, etc.
- **Science** - Physics, chemistry, biology, experiments, etc.
- **History** - Wars, civilizations, historical events, etc.
- **IoT** - Arduino, sensors, embedded systems, etc.
- **English** - Literature, grammar, essays, poetry, etc.

Files that don't match any subject go to the "Uncategorized" folder.

## 🔧 Configuration

You can modify these settings in `app.py`:

- **Upload folder**: `UPLOAD_FOLDER = 'uploads'`
- **Organized files folder**: `SORTED_FOLDER = 'sorted_files'`
- **Max file size**: `MAX_CONTENT_LENGTH = 16 * 1024 * 1024` (16MB)
- **Allowed extensions**: `ALLOWED_EXTENSIONS = {'pdf', 'txt'}`
- **Server port**: `port=5000`

## 🧪 Testing

Run the test suite:

```bash
pytest tests/
```

Run with coverage:

```bash
pytest --cov=. tests/
```

## 🐛 Troubleshooting

### Port already in use
If port 5000 is already in use, change it in `app.py`:
```python
app.run(host='127.0.0.1', port=5001, debug=True)
```

### PDF text extraction fails
Some PDFs are image-based and don't contain extractable text. Edu Buddy will fall back to filename-based classification.

### File not organizing correctly
The classifier uses keywords to detect subjects. If a file contains mixed content, it might be classified incorrectly. You can manually move it to the correct folder.

### Dependencies installation fails
Make sure you have Python 3.8+ and pip installed:
```bash
python --version
pip --version
```

## 📸 Screenshots

### Upload Interface
![Upload Interface Placeholder]
*Clean, simple interface for uploading study files*

### Results Page
![Results Page Placeholder]
*Shows detected subject and file location*

## 🔗 Links

- **GitHub Repository**: [Add your GitHub link here]
- **AWS Builder Center Blog**: [Add your blog link here]

## 🎓 Future Enhancements

- Support for DOCX, PPTX files
- Batch upload and processing
- Custom subject categories
- Confidence score display
- File preview before organization
- Undo/move file functionality
- Search within organized files
- Statistics dashboard

## 📝 License

This project is open source and available for educational purposes.

## 🙏 Acknowledgments

Built with Flask, scikit-learn, and PyPDF2. Designed for lazy students who want to automate boring tasks!

---

**Made with ❤️ by a lazy student who hates organizing files manually**
