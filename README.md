# AI-Powered Fraudulent Email Detector

A sophisticated email fraud detection system using state-of-the-art AI technologies including transformer models, ensemble machine learning, and advanced pattern recognition.

## Features

### Latest AI Technologies

1. **Transformer-Based Deep Learning**
   - Uses DistilBERT pre-trained models
   - Advanced natural language understanding
   - Context-aware email analysis

2. **Ensemble Machine Learning**
   - Random Forest Classifier
   - Gradient Boosting
   - Naive Bayes
   - Logistic Regression
   - Combined predictions for higher accuracy

3. **Multi-Layer Detection System**
   - Rule-based fraud indicators
   - URL and domain analysis
   - Linguistic pattern detection
   - Personal information request detection
   - Domain spoofing detection

### Detection Capabilities

- Phishing emails
- CEO fraud / Business Email Compromise (BEC)
- Lottery and prize scams
- Fake account suspension notices
- Tech support scams
- Tax and IRS scams
- Malicious URL detection
- Domain spoofing
- Urgency and pressure tactics
- Request for personal/financial information

## Installation

### Prerequisites

Python 3.8 or higher

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Quick Install (Essential packages)

```bash
pip install transformers torch scikit-learn numpy
```

## Usage

### Basic Usage

```python
from fraud_email_detector import detect_fraud

email = """
URGENT: Your account will be suspended unless you verify now!
Click here: http://suspicious-link.tk/verify
"""

results = detect_fraud(
    email_text=email,
    sender_email="phishing@suspicious.tk",
    subject="URGENT: Account Suspended"
)

print(f"Fraud Score: {results['fraud_score']}%")
print(f"Is Fraud: {results['is_fraud']}")
print(f"Indicators: {results['indicators']}")
```

### Advanced Usage

```python
from fraud_email_detector import FraudEmailDetector

# Initialize detector with custom settings
detector = FraudEmailDetector(
    use_transformers=True,  # Enable transformer models
    use_ensemble=True       # Enable ensemble ML
)

# Analyze email
results = detector.analyze_email(
    email_text=email_body,
    sender_email=sender,
    subject=subject_line
)

# Get human-readable verdict
verdict = detector.get_fraud_verdict(results)
print(verdict)
```

### Run Examples

```bash
# Run the main detector with built-in examples
python fraud_email_detector.py

# Run comprehensive example suite
python example_usage.py
```

## How It Works

### Multi-Layer Detection Architecture

```
Email Input
    ↓
┌───────────────────────────────────────┐
│  1. Rule-Based Analysis (25%)        │
│     • Fraud keywords                  │
│     • Suspicious domains              │
│     • Urgency tactics                 │
└───────────────────────────────────────┘
    ↓
┌───────────────────────────────────────┐
│  2. Transformer Analysis (30%)        │
│     • DistilBERT NLP model           │
│     • Sentiment analysis              │
│     • Context understanding           │
└───────────────────────────────────────┘
    ↓
┌───────────────────────────────────────┐
│  3. Ensemble ML (25%)                 │
│     • Random Forest                   │
│     • Gradient Boosting               │
│     • Naive Bayes                     │
│     • Logistic Regression             │
└───────────────────────────────────────┘
    ↓
┌───────────────────────────────────────┐
│  4. URL Analysis (10%)                │
│     • IP address detection            │
│     • Suspicious TLDs                 │
│     • Domain spoofing                 │
│     • URL shorteners                  │
└───────────────────────────────────────┘
    ↓
┌───────────────────────────────────────┐
│  5. Linguistic Analysis (10%)         │
│     • Capitalization patterns         │
│     • Grammar/spelling                │
│     • PII requests                    │
│     • Excessive punctuation           │
└───────────────────────────────────────┘
    ↓
┌───────────────────────────────────────┐
│  Weighted Score Aggregation           │
│  → Final Fraud Score (0-100%)         │
└───────────────────────────────────────┘
```

## Response Format

```python
{
    'is_fraud': True,           # Boolean verdict
    'fraud_score': 87.5,        # Score from 0-100
    'confidence': 0.75,         # Confidence level
    'indicators': [             # List of red flags found
        'Fraud keywords detected: urgent, verify',
        'Suspicious domain TLD: example.tk',
        'Multiple urgency/pressure tactics detected'
    ],
    'analysis': {               # Detailed analysis scores
        'rule_based_score': 0.7,
        'transformer_sentiment': 'NEGATIVE',
        'ensemble_score': 0.85,
        'urls_found': 1,
        'linguistic_score': 0.3
    }
}
```

## Fraud Score Interpretation

| Score Range | Verdict | Action |
|------------|---------|--------|
| 75-100% | 🚨 HIGHLY LIKELY FRAUD | Do not respond or click any links |
| 50-74% | ⚠️ SUSPICIOUS | Exercise extreme caution |
| 25-49% | ⚡ POTENTIALLY RISKY | Verify sender before taking action |
| 0-24% | ✓ LIKELY LEGITIMATE | But always remain cautious |

## Common Fraud Indicators Detected

- **Urgency/Pressure Tactics**: "Act now", "Limited time", "Expires today"
- **Account Threats**: "Suspended", "Locked", "Will be closed"
- **Verification Requests**: "Verify your account", "Confirm identity"
- **Prize/Money Scams**: "You won", "Congratulations", "Claim your prize"
- **Personal Info Requests**: Asking for SSN, credit card, passwords
- **Suspicious URLs**: IP addresses, unusual TLDs, URL shorteners
- **Domain Spoofing**: Similar to legitimate domains (paypa1.com vs paypal.com)
- **Poor Grammar**: Unusual spelling, excessive punctuation

## Performance Considerations

### Resource Usage

- **Lightweight Mode** (ensemble only): ~100MB RAM
- **Full Mode** (with transformers): ~1-2GB RAM
- **Processing Time**:
  - Ensemble only: ~50-100ms per email
  - With transformers: ~200-500ms per email

### Optimization Tips

```python
# For batch processing, reuse detector instance
detector = FraudEmailDetector()
for email in emails:
    results = detector.analyze_email(email)

# For resource-constrained environments
detector = FraudEmailDetector(
    use_transformers=False,  # Disable heavy models
    use_ensemble=True
)
```

## Customization

### Add Custom Fraud Keywords

```python
detector = FraudEmailDetector()
detector.fraud_keywords.extend([
    'custom keyword 1',
    'custom keyword 2'
])
```

### Add Custom Suspicious Domains

```python
detector.suspicious_domains.extend([
    'suspicious-domain',
    'fake-site'
])
```

## Examples Included

The `example_usage.py` file includes:

1. **Basic Usage**: Quick fraud detection
2. **Detailed Analysis**: Full feature demonstration
3. **Batch Processing**: Analyze multiple emails
4. **Real-World Phishing**: Common phishing patterns
5. **Legitimate Emails**: Test false positive rate

## Limitations

- Requires internet connection for first-time model download
- Not 100% accurate (no fraud detection system is)
- May have false positives with legitimate urgent business emails
- Pre-trained on general text, not specifically fraud emails
- Performance depends on email dataset quality

## Future Enhancements

- [ ] Fine-tune transformer model on actual phishing dataset
- [ ] Add image/attachment analysis
- [ ] Real-time threat intelligence integration
- [ ] Email header analysis (SPF, DKIM, DMARC)
- [ ] Browser extension for Gmail/Outlook
- [ ] API endpoint for email client integration
- [ ] Active learning from user feedback

## Best Practices

1. **Always verify** suspicious emails through official channels
2. **Never click links** in unexpected emails
3. **Check sender address** carefully for spoofing
4. **Look for HTTPS** and valid certificates on websites
5. **Contact companies directly** using known contact info
6. **Report phishing** to IT/security team
7. **Enable 2FA** on all important accounts

## Contributing

Contributions welcome! Areas for improvement:

- Additional fraud patterns
- More sophisticated URL analysis
- Better linguistic analysis
- Performance optimizations
- More test cases

## License

MIT License - feel free to use in your projects

## Disclaimer

This tool is for educational and protective purposes only. It provides probabilistic assessments and should not be the sole basis for security decisions. Always use multiple layers of security and verify suspicious emails through official channels.

## Support

For issues or questions:
- Check the examples in `example_usage.py`
- Review the source code documentation
- Test with the built-in examples first

## Version

Version: 1.0.0
Last Updated: 2025

---

**Stay safe online!**
