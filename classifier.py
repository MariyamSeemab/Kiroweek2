# Text classifier module - ML-based subject detection for Edu Buddy
import PyPDF2
import logging
from typing import Optional

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extract text content from a PDF file.
    
    Args:
        file_path: Path to the PDF file
        
    Returns:
        Extracted text content, or empty string if extraction fails
    """
    try:
        text = ""
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            
            # Extract text from all pages
            for page in pdf_reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + " "
        
        return text.strip()
    
    except Exception as e:
        logger.error(f"Error extracting text from PDF {file_path}: {e}")
        return ""


def extract_text_from_txt(file_path: str) -> str:
    """
    Read text content from a text file.
    
    Args:
        file_path: Path to the text file
        
    Returns:
        Text content, or empty string if reading fails
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read()
        return text.strip()
    
    except UnicodeDecodeError:
        # Try with different encoding
        try:
            with open(file_path, 'r', encoding='latin-1') as file:
                text = file.read()
            return text.strip()
        except Exception as e:
            logger.error(f"Error reading text file {file_path}: {e}")
            return ""
    
    except Exception as e:
        logger.error(f"Error reading text file {file_path}: {e}")
        return ""



from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from typing import Tuple


def train_classifier() -> Tuple[TfidfVectorizer, MultinomialNB]:
    """
    Train the ML classifier using predefined subject samples.
    
    Returns:
        Tuple of (trained vectorizer, trained classifier)
    """
    # Training data for each subject
    training_data = {
        'Math': [
            'equation algebra calculus theorem geometry trigonometry derivative integral',
            'mathematics formula proof polynomial quadratic linear function graph',
            'solve calculate compute number variable coefficient matrix vector',
            'pythagorean sine cosine tangent angle triangle circle radius',
            'statistics probability mean median mode standard deviation'
        ],
        'Science': [
            'experiment hypothesis theory observation data analysis research',
            'physics chemistry biology molecule atom electron proton neutron',
            'cell organism DNA genetics evolution species ecosystem',
            'force energy motion velocity acceleration gravity mass weight',
            'chemical reaction compound element periodic table laboratory'
        ],
        'History': [
            'century war civilization empire revolution ancient medieval modern',
            'historical event timeline dynasty kingdom republic democracy',
            'culture society politics government treaty constitution',
            'battle conquest independence colonization migration settlement',
            'artifact archaeology monument document manuscript chronicle'
        ],
        'IoT': [
            'sensor arduino raspberry pi microcontroller embedded system',
            'mqtt protocol connectivity network wireless bluetooth wifi',
            'actuator device gateway cloud platform automation',
            'smart home internet of things iot edge computing',
            'firmware programming circuit board gpio pin digital analog'
        ],
        'English': [
            'literature novel poetry essay story narrative fiction',
            'grammar syntax vocabulary writing composition rhetoric',
            'author poet writer character plot theme setting',
            'metaphor simile alliteration personification imagery symbolism',
            'paragraph sentence clause phrase verb noun adjective'
        ]
    }
    
    # Prepare training samples and labels
    texts = []
    labels = []
    
    for subject, samples in training_data.items():
        for sample in samples:
            texts.append(sample)
            labels.append(subject)
    
    # Train TF-IDF vectorizer
    vectorizer = TfidfVectorizer(max_features=200, stop_words='english')
    X_train = vectorizer.fit_transform(texts)
    
    # Train Naive Bayes classifier
    classifier = MultinomialNB()
    classifier.fit(X_train, labels)
    
    logger.info("Edu Buddy classifier trained successfully")
    
    return vectorizer, classifier


# Initialize classifier on module load
_vectorizer, _classifier = train_classifier()



def classify_text(text: str, vectorizer=None, classifier=None, confidence_threshold: float = 0.3) -> str:
    """
    Classify text content into a subject category.
    
    Args:
        text: Text content to classify
        vectorizer: TF-IDF vectorizer (uses global if None)
        classifier: Trained classifier (uses global if None)
        confidence_threshold: Minimum confidence for classification
        
    Returns:
        Subject name or "Uncategorized" if confidence is low
    """
    # Use global classifier if not provided
    if vectorizer is None:
        vectorizer = _vectorizer
    if classifier is None:
        classifier = _classifier
    
    # Handle empty text
    if not text or len(text.strip()) < 10:
        return "Uncategorized"
    
    try:
        # Vectorize the text
        X = vectorizer.transform([text])
        
        # Get prediction probabilities
        probabilities = classifier.predict_proba(X)[0]
        max_probability = max(probabilities)
        
        # Check confidence threshold
        if max_probability < confidence_threshold:
            logger.info(f"Low confidence ({max_probability:.2f}), classifying as Uncategorized")
            return "Uncategorized"
        
        # Get prediction
        prediction = classifier.predict(X)[0]
        logger.info(f"Classified as {prediction} with confidence {max_probability:.2f}")
        
        return prediction
    
    except Exception as e:
        logger.error(f"Error during classification: {e}")
        return "Uncategorized"


def classify_by_filename(filename: str) -> str:
    """
    Attempt to classify based on filename keywords.
    Fallback method when text extraction fails.
    
    Args:
        filename: Name of the file
        
    Returns:
        Subject name or "Uncategorized"
    """
    filename_lower = filename.lower()
    
    # Subject keywords in filenames
    subject_keywords = {
        'Math': ['math', 'algebra', 'calculus', 'geometry', 'trigonometry', 'statistics'],
        'Science': ['science', 'physics', 'chemistry', 'biology', 'lab', 'experiment'],
        'History': ['history', 'historical', 'ancient', 'medieval', 'war', 'civilization'],
        'IoT': ['iot', 'arduino', 'raspberry', 'sensor', 'embedded', 'microcontroller'],
        'English': ['english', 'literature', 'essay', 'grammar', 'writing', 'novel']
    }
    
    for subject, keywords in subject_keywords.items():
        for keyword in keywords:
            if keyword in filename_lower:
                logger.info(f"Classified by filename as {subject}")
                return subject
    
    return "Uncategorized"
