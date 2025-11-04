"""
AI-Powered Fraudulent Email Detector

This module uses state-of-the-art AI technologies including:
- Transformer-based models (DistilBERT) for deep learning classification
- TF-IDF vectorization with ensemble learning
- URL and domain analysis
- Linguistic pattern detection
- Multi-model ensemble approach
"""

import re
import warnings
from typing import Dict, List, Tuple, Optional
from urllib.parse import urlparse
import numpy as np

warnings.filterwarnings('ignore')

# Try importing ML libraries with graceful fallbacks
try:
    from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline
    import torch
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False
    print("Warning: transformers library not available. Install with: pip install transformers torch")

try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
    from sklearn.naive_bayes import MultinomialNB
    from sklearn.linear_model import LogisticRegression
    SKLEARN_AVAILABLE = True
except ImportError:
    SKLEARN_AVAILABLE = False
    print("Warning: scikit-learn not available. Install with: pip install scikit-learn")


class FraudEmailDetector:
    """
    Advanced AI-powered email fraud detection system using multiple detection strategies.
    """

    def __init__(self, use_transformers: bool = True, use_ensemble: bool = True):
        """
        Initialize the fraud detector.

        Args:
            use_transformers: Whether to use transformer-based models (requires more resources)
            use_ensemble: Whether to use ensemble of traditional ML models
        """
        self.use_transformers = use_transformers and TRANSFORMERS_AVAILABLE
        self.use_ensemble = use_ensemble and SKLEARN_AVAILABLE

        # Fraud indicators
        self.fraud_keywords = [
            'urgent', 'verify', 'suspended', 'click here', 'confirm your account',
            'unusual activity', 'verify your identity', 'account will be closed',
            'limited time', 'act now', 'congratulations', 'you have won',
            'claim your prize', 'nigerian prince', 'lottery', 'inheritance',
            'wire transfer', 'bank account', 'social security', 'password',
            'credit card', 'expires today', 'suspended account', 'reactivate',
            'security alert', 'fraud alert', 'update payment', 'billing problem'
        ]

        self.suspicious_domains = [
            'tempmail', 'guerrillamail', '10minutemail', 'throwaway',
            'mailinator', 'maildrop', 'yopmail'
        ]

        # Initialize transformer model if available
        if self.use_transformers:
            self._init_transformer_model()

        # Initialize traditional ML models
        if self.use_ensemble:
            self._init_ensemble_models()

    def _init_transformer_model(self):
        """Initialize pre-trained transformer model for phishing detection."""
        try:
            # Using a lightweight DistilBERT model fine-tuned for text classification
            # In production, you'd use a model fine-tuned on phishing emails
            model_name = "distilbert-base-uncased-finetuned-sst-2-english"

            self.tokenizer = AutoTokenizer.from_pretrained(model_name)
            self.transformer_model = AutoModelForSequenceClassification.from_pretrained(model_name)
            self.sentiment_pipeline = pipeline(
                "sentiment-analysis",
                model=self.transformer_model,
                tokenizer=self.tokenizer,
                device=-1  # Use CPU
            )
            print("✓ Transformer model loaded successfully")
        except Exception as e:
            print(f"Warning: Could not load transformer model: {e}")
            self.use_transformers = False

    def _init_ensemble_models(self):
        """Initialize ensemble of traditional ML models."""
        self.vectorizer = TfidfVectorizer(
            max_features=5000,
            ngram_range=(1, 3),
            stop_words='english'
        )

        # Ensemble of classifiers
        self.classifiers = {
            'random_forest': RandomForestClassifier(n_estimators=100, random_state=42),
            'gradient_boosting': GradientBoostingClassifier(n_estimators=100, random_state=42),
            'naive_bayes': MultinomialNB(),
            'logistic_regression': LogisticRegression(max_iter=1000, random_state=42)
        }

        # Pre-train with synthetic examples
        self._pretrain_models()

    def _pretrain_models(self):
        """Pre-train models with synthetic fraud examples."""
        # Synthetic training data (in production, use real labeled dataset)
        fraud_examples = [
            "URGENT: Your account will be suspended unless you verify immediately",
            "Congratulations! You've won $1,000,000. Click here to claim",
            "Security Alert: Unusual activity detected. Confirm your identity now",
            "Your payment method has expired. Update your credit card information",
            "Act now! Limited time offer expires today. Wire transfer required",
            "We need to verify your social security number for security purposes",
            "Your package is waiting. Click to confirm delivery address",
            "Banking alert: Your account has been locked. Reset password now",
            "You have inherited money from a distant relative. Provide bank details",
            "Verify your account or it will be permanently deleted",
        ]

        legitimate_examples = [
            "Meeting reminder: Team sync scheduled for tomorrow at 2 PM",
            "Your order has shipped and will arrive in 3-5 business days",
            "Weekly newsletter: Check out our latest blog posts",
            "Thank you for your recent purchase. Here is your receipt",
            "Reminder: Your subscription renews next month",
            "Project update: Sprint review notes are now available",
            "Your monthly statement is ready to view in your account",
            "Welcome to our service! Here's how to get started",
            "Invitation: Join us for our annual conference next month",
            "Your support ticket has been resolved. Please rate our service",
        ]

        X_train = fraud_examples + legitimate_examples
        y_train = [1] * len(fraud_examples) + [0] * len(legitimate_examples)

        # Train vectorizer and classifiers
        X_vectorized = self.vectorizer.fit_transform(X_train)

        for name, clf in self.classifiers.items():
            clf.fit(X_vectorized, y_train)

    def analyze_email(self, email_text: str, sender_email: str = None,
                     subject: str = None) -> Dict:
        """
        Analyze an email for fraud indicators.

        Args:
            email_text: The body of the email
            sender_email: The sender's email address (optional)
            subject: The email subject line (optional)

        Returns:
            Dictionary containing fraud analysis results
        """
        results = {
            'is_fraud': False,
            'confidence': 0.0,
            'fraud_score': 0.0,
            'indicators': [],
            'analysis': {}
        }

        # Combine all text for analysis
        full_text = f"{subject or ''} {email_text}"

        # 1. Rule-based analysis
        rule_based_score = self._rule_based_analysis(full_text, sender_email, results)

        # 2. Transformer-based analysis
        transformer_score = 0.0
        if self.use_transformers:
            transformer_score = self._transformer_analysis(full_text, results)

        # 3. Traditional ML ensemble analysis
        ensemble_score = 0.0
        if self.use_ensemble:
            ensemble_score = self._ensemble_analysis(full_text, results)

        # 4. URL and link analysis
        url_score = self._url_analysis(email_text, results)

        # 5. Linguistic pattern analysis
        linguistic_score = self._linguistic_analysis(full_text, results)

        # Combine scores with weights
        weights = {
            'rule_based': 0.25,
            'transformer': 0.30,
            'ensemble': 0.25,
            'url': 0.10,
            'linguistic': 0.10
        }

        total_score = (
            rule_based_score * weights['rule_based'] +
            transformer_score * weights['transformer'] +
            ensemble_score * weights['ensemble'] +
            url_score * weights['url'] +
            linguistic_score * weights['linguistic']
        )

        results['fraud_score'] = round(total_score * 100, 2)
        results['is_fraud'] = total_score > 0.5
        results['confidence'] = round(abs(total_score - 0.5) * 2, 2)

        return results

    def _rule_based_analysis(self, text: str, sender_email: Optional[str],
                            results: Dict) -> float:
        """Analyze email using rule-based fraud indicators."""
        score = 0.0
        text_lower = text.lower()

        # Check for fraud keywords
        keyword_matches = [kw for kw in self.fraud_keywords if kw in text_lower]
        if keyword_matches:
            results['indicators'].append(f"Fraud keywords detected: {', '.join(keyword_matches[:3])}")
            score += min(len(keyword_matches) * 0.1, 0.5)

        # Check sender domain
        if sender_email:
            domain = sender_email.split('@')[-1] if '@' in sender_email else ''
            if any(susp in domain.lower() for susp in self.suspicious_domains):
                results['indicators'].append(f"Suspicious sender domain: {domain}")
                score += 0.3

        # Check for urgency and pressure tactics
        urgency_patterns = [r'urgent', r'immediate', r'act now', r'expires (today|soon)',
                          r'limited time', r'asap', r'right away']
        urgency_count = sum(1 for pattern in urgency_patterns
                          if re.search(pattern, text_lower))
        if urgency_count >= 2:
            results['indicators'].append("Multiple urgency/pressure tactics detected")
            score += 0.2

        results['analysis']['rule_based_score'] = round(score, 2)
        return min(score, 1.0)

    def _transformer_analysis(self, text: str, results: Dict) -> float:
        """Analyze email using transformer-based deep learning."""
        try:
            # Truncate text to model's max length
            text = text[:512]

            # Get sentiment (negative sentiment often correlates with phishing)
            result = self.sentiment_pipeline(text)[0]

            # Convert sentiment to fraud score
            # Phishing emails often have negative/urgent sentiment
            score = 0.5 if result['label'] == 'NEGATIVE' else 0.2
            confidence = result['score']

            results['analysis']['transformer_sentiment'] = result['label']
            results['analysis']['transformer_confidence'] = round(confidence, 2)

            return score
        except Exception as e:
            print(f"Transformer analysis error: {e}")
            return 0.0

    def _ensemble_analysis(self, text: str, results: Dict) -> float:
        """Analyze email using ensemble of ML classifiers."""
        try:
            # Vectorize the text
            X = self.vectorizer.transform([text])

            # Get predictions from all classifiers
            predictions = []
            for name, clf in self.classifiers.items():
                pred_proba = clf.predict_proba(X)[0][1]  # Probability of fraud class
                predictions.append(pred_proba)

            # Ensemble: average of all predictions
            ensemble_score = np.mean(predictions)

            results['analysis']['ensemble_predictions'] = {
                name: round(pred, 2)
                for name, pred in zip(self.classifiers.keys(), predictions)
            }
            results['analysis']['ensemble_score'] = round(ensemble_score, 2)

            return ensemble_score
        except Exception as e:
            print(f"Ensemble analysis error: {e}")
            return 0.0

    def _url_analysis(self, text: str, results: Dict) -> float:
        """Analyze URLs in the email for suspicious patterns."""
        score = 0.0

        # Extract URLs
        url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
        urls = re.findall(url_pattern, text)

        if urls:
            results['analysis']['urls_found'] = len(urls)

            # Check for suspicious URL patterns
            for url in urls:
                parsed = urlparse(url)
                domain = parsed.netloc.lower()

                # Check for IP addresses instead of domain names
                if re.match(r'^\d+\.\d+\.\d+\.\d+', domain):
                    results['indicators'].append("URL uses IP address instead of domain name")
                    score += 0.3

                # Check for suspicious TLDs
                suspicious_tlds = ['.tk', '.ml', '.ga', '.cf', '.gq', '.xyz', '.top']
                if any(domain.endswith(tld) for tld in suspicious_tlds):
                    results['indicators'].append(f"Suspicious domain TLD: {domain}")
                    score += 0.2

                # Check for URL shorteners (can hide malicious links)
                shorteners = ['bit.ly', 'tinyurl', 'goo.gl', 't.co', 'ow.ly']
                if any(short in domain for short in shorteners):
                    results['indicators'].append("URL shortener detected")
                    score += 0.15

                # Check for misspelled popular domains
                popular = ['paypal', 'amazon', 'google', 'microsoft', 'apple', 'facebook']
                for pop in popular:
                    if pop in domain and not domain.endswith(f'{pop}.com'):
                        results['indicators'].append(f"Possible domain spoofing: {domain}")
                        score += 0.4

        return min(score, 1.0)

    def _linguistic_analysis(self, text: str, results: Dict) -> float:
        """Analyze linguistic patterns that indicate fraud."""
        score = 0.0

        # Check for excessive punctuation (!!!, ???)
        if re.search(r'[!?]{3,}', text):
            results['indicators'].append("Excessive punctuation detected")
            score += 0.1

        # Check for ALL CAPS (shouting/urgency)
        words = text.split()
        caps_ratio = sum(1 for w in words if w.isupper() and len(w) > 2) / max(len(words), 1)
        if caps_ratio > 0.3:
            results['indicators'].append("Excessive use of capital letters")
            score += 0.15

        # Check for poor grammar/spelling patterns
        grammar_issues = [
            r'\b(recieve|seperate|definately|occured)\b',  # Common misspellings
            r'\s{2,}',  # Multiple spaces
        ]
        if any(re.search(pattern, text) for pattern in grammar_issues):
            score += 0.1

        # Check for personal information requests
        pii_patterns = [
            r'social security number', r'SSN', r'credit card', r'bank account',
            r'routing number', r'password', r'PIN', r'date of birth', r'mother\'s maiden'
        ]
        pii_matches = sum(1 for pattern in pii_patterns if re.search(pattern, text, re.I))
        if pii_matches >= 2:
            results['indicators'].append("Requests for personal/financial information")
            score += 0.3

        results['analysis']['linguistic_score'] = round(score, 2)
        return min(score, 1.0)

    def get_fraud_verdict(self, results: Dict) -> str:
        """
        Get a human-readable verdict based on fraud score.

        Args:
            results: Analysis results from analyze_email()

        Returns:
            String verdict
        """
        score = results['fraud_score']

        if score >= 75:
            return "🚨 HIGHLY LIKELY FRAUD - Do not respond or click any links"
        elif score >= 50:
            return "⚠️ SUSPICIOUS - Exercise extreme caution"
        elif score >= 25:
            return "⚡ POTENTIALLY RISKY - Verify sender before taking action"
        else:
            return "✓ LIKELY LEGITIMATE - But always remain cautious"


def detect_fraud(email_text: str, sender_email: str = None,
                subject: str = None) -> Dict:
    """
    Convenience function to quickly analyze an email for fraud.

    Args:
        email_text: The body of the email
        sender_email: The sender's email address (optional)
        subject: The email subject line (optional)

    Returns:
        Dictionary containing fraud analysis results
    """
    detector = FraudEmailDetector()
    return detector.analyze_email(email_text, sender_email, subject)


if __name__ == "__main__":
    # Example usage
    print("=" * 70)
    print("AI-Powered Fraudulent Email Detector")
    print("=" * 70)

    # Example fraudulent email
    fraud_email = """
    URGENT: Your PayPal account has been suspended!

    Dear valued customer,

    We detected unusual activity on your account. Your account will be
    permanently closed unless you verify your identity immediately.

    Click here to verify: http://paypa1-secure.tk/verify

    You have 24 hours to act or your account will be deleted forever!

    Thank you,
    PayPal Security Team
    """

    # Example legitimate email
    legit_email = """
    Hi there,

    Thanks for attending our webinar last week! We've uploaded the recording
    and slides to our website.

    You can access them anytime from your dashboard.

    Looking forward to seeing you at next month's session.

    Best regards,
    The Team
    """

    detector = FraudEmailDetector()

    print("\n📧 Analyzing Email #1 (Suspected Fraud):")
    print("-" * 70)
    results1 = detector.analyze_email(
        fraud_email,
        sender_email="security@paypa1-verify.tk",
        subject="URGENT: Account Suspended"
    )

    print(f"Fraud Score: {results1['fraud_score']}%")
    print(f"Verdict: {detector.get_fraud_verdict(results1)}")
    print(f"\nIndicators found:")
    for indicator in results1['indicators']:
        print(f"  • {indicator}")
    print(f"\nDetailed Analysis: {results1['analysis']}")

    print("\n" + "=" * 70)
    print("\n📧 Analyzing Email #2 (Legitimate):")
    print("-" * 70)
    results2 = detector.analyze_email(
        legit_email,
        sender_email="team@company.com",
        subject="Webinar Recording Available"
    )

    print(f"Fraud Score: {results2['fraud_score']}%")
    print(f"Verdict: {detector.get_fraud_verdict(results2)}")
    print(f"\nIndicators found:")
    for indicator in results2['indicators']:
        print(f"  • {indicator}")
    print(f"\nDetailed Analysis: {results2['analysis']}")
    print("\n" + "=" * 70)
