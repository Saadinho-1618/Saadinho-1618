"""
Example Usage: AI-Powered Fraudulent Email Detector

This script demonstrates various ways to use the fraud email detector.
"""

from fraud_email_detector import FraudEmailDetector, detect_fraud


def example_1_basic_usage():
    """Basic usage with the convenience function."""
    print("\n" + "="*70)
    print("EXAMPLE 1: Basic Usage")
    print("="*70)

    email = """
    Hello,

    Your package delivery failed. Please update your address here:
    http://fedex-tracking.tk/update?id=12345

    Failure to update within 48 hours will result in package return.

    FedEx Delivery Service
    """

    results = detect_fraud(
        email_text=email,
        sender_email="delivery@fedex-update.tk",
        subject="Package Delivery Failed"
    )

    print(f"Is Fraud: {results['is_fraud']}")
    print(f"Fraud Score: {results['fraud_score']}%")
    print(f"Confidence: {results['confidence']}")
    print(f"\nIndicators: {results['indicators']}")


def example_2_detailed_analysis():
    """Detailed analysis with full detector features."""
    print("\n" + "="*70)
    print("EXAMPLE 2: Detailed Analysis")
    print("="*70)

    # Initialize detector with all features
    detector = FraudEmailDetector(
        use_transformers=True,
        use_ensemble=True
    )

    email = """
    URGENT ACTION REQUIRED!!!

    Your Amazon Prime membership payment has FAILED. Your account will be
    SUSPENDED in 24 hours unless you update your credit card immediately.

    Click here NOW: http://amazon-prime.xyz/billing/update

    This is your FINAL WARNING!

    Amazon Billing Department
    """

    results = detector.analyze_email(
        email_text=email,
        sender_email="billing@amazon-support.xyz",
        subject="URGENT: Payment Failed - Account Suspension"
    )

    print(f"\n🎯 Verdict: {detector.get_fraud_verdict(results)}")
    print(f"\n📊 Fraud Score: {results['fraud_score']}%")
    print(f"🎲 Confidence: {results['confidence']}")

    print(f"\n⚠️ Fraud Indicators ({len(results['indicators'])}):")
    for i, indicator in enumerate(results['indicators'], 1):
        print(f"   {i}. {indicator}")

    print(f"\n🔍 Detailed Analysis:")
    for key, value in results['analysis'].items():
        print(f"   {key}: {value}")


def example_3_batch_processing():
    """Process multiple emails in batch."""
    print("\n" + "="*70)
    print("EXAMPLE 3: Batch Processing")
    print("="*70)

    detector = FraudEmailDetector()

    emails = [
        {
            'subject': 'Meeting Tomorrow',
            'sender': 'colleague@company.com',
            'body': 'Just a reminder about our meeting tomorrow at 2 PM.'
        },
        {
            'subject': 'VERIFY YOUR ACCOUNT NOW',
            'sender': 'security@bankofamerica-secure.tk',
            'body': 'Your account has been locked. Click here to verify: http://boa.tk/verify'
        },
        {
            'subject': 'Project Update',
            'sender': 'manager@company.com',
            'body': 'The project is on track. Great work team!'
        },
        {
            'subject': 'You Won the Lottery!',
            'sender': 'winner@lottery.xyz',
            'body': 'Congratulations! You won $5,000,000. Send us your bank details to claim.'
        }
    ]

    print("\nProcessing emails...\n")

    for i, email in enumerate(emails, 1):
        results = detector.analyze_email(
            email_text=email['body'],
            sender_email=email['sender'],
            subject=email['subject']
        )

        status = "🚨 FRAUD" if results['is_fraud'] else "✓ SAFE"
        print(f"Email {i}: {status} ({results['fraud_score']}%) - {email['subject'][:40]}")


def example_4_real_world_phishing():
    """Analyze real-world phishing patterns."""
    print("\n" + "="*70)
    print("EXAMPLE 4: Real-World Phishing Patterns")
    print("="*70)

    detector = FraudEmailDetector()

    # Common phishing patterns
    patterns = {
        "CEO Fraud": {
            'email': """
            Hi team,

            I need you to process an urgent wire transfer. I'm in a meeting
            and can't call. Please wire $50,000 to account 123456789.

            Time sensitive - do this ASAP.

            John Smith, CEO
            """,
            'sender': 'johnsmith@gmail.com',
            'subject': 'Urgent: Wire Transfer Needed'
        },
        "Tax Scam": {
            'email': """
            Official IRS Notice:

            You owe $12,479 in back taxes. Failure to pay within 72 hours
            will result in criminal charges and arrest.

            Call immediately: 1-800-IRS-FAKE

            Federal Tax Collection Agency
            """,
            'sender': 'notices@irs-collection.xyz',
            'subject': 'IRS: Final Notice - Legal Action Pending'
        },
        "Tech Support Scam": {
            'email': """
            Microsoft Security Alert:

            We detected a virus on your computer. Your Windows license
            will expire in 24 hours.

            Call our certified technicians: 1-800-MICROSOFT
            Remote access code: 123456

            Microsoft Support Team
            """,
            'sender': 'support@microsoft-security.tk',
            'subject': 'Critical Security Alert - Virus Detected'
        }
    }

    for pattern_name, data in patterns.items():
        print(f"\n📧 {pattern_name}:")
        print("-" * 70)

        results = detector.analyze_email(
            email_text=data['email'],
            sender_email=data['sender'],
            subject=data['subject']
        )

        print(f"Verdict: {detector.get_fraud_verdict(results)}")
        print(f"Score: {results['fraud_score']}%")
        print(f"Top Indicators: {results['indicators'][:2]}")


def example_5_legitimate_emails():
    """Test with legitimate business emails."""
    print("\n" + "="*70)
    print("EXAMPLE 5: Legitimate Business Emails")
    print("="*70)

    detector = FraudEmailDetector()

    legit_emails = [
        {
            'type': 'Receipt',
            'email': """
            Thank you for your purchase!

            Order #12345
            Item: Laptop Computer - $1,299.99
            Shipping: $15.00
            Total: $1,314.99

            Track your order: https://amazon.com/orders/12345

            Questions? Reply to this email or visit our help center.
            """,
            'sender': 'no-reply@amazon.com',
            'subject': 'Your Amazon Order #12345'
        },
        {
            'type': 'Newsletter',
            'email': """
            Weekly Tech Digest

            Top stories this week:
            • New AI breakthroughs in healthcare
            • Latest smartphone reviews
            • Cybersecurity tips for remote work

            Read more on our blog: https://techdigest.com/weekly

            Unsubscribe | Manage Preferences
            """,
            'sender': 'newsletter@techdigest.com',
            'subject': 'Your Weekly Tech Digest'
        },
        {
            'type': 'Bank Alert',
            'email': """
            Account Alert

            A large transaction of $2,500 was processed on your account
            ending in 1234.

            If this was you, no action needed. If you don't recognize this
            transaction, please log in to your account at www.chase.com
            or call the number on the back of your card.

            Chase Bank
            """,
            'sender': 'alerts@chase.com',
            'subject': 'Account Alert: Large Transaction'
        }
    ]

    print("\nAnalyzing legitimate emails...\n")

    for email_data in legit_emails:
        results = detector.analyze_email(
            email_text=email_data['email'],
            sender_email=email_data['sender'],
            subject=email_data['subject']
        )

        print(f"{email_data['type']}:")
        print(f"  Score: {results['fraud_score']}%")
        print(f"  Verdict: {'SAFE ✓' if not results['is_fraud'] else 'SUSPICIOUS ⚠️'}")
        if results['indicators']:
            print(f"  Note: {results['indicators'][0]}")
        print()


if __name__ == "__main__":
    print("\n" + "█"*70)
    print("█" + " "*68 + "█")
    print("█" + "  AI-POWERED FRAUDULENT EMAIL DETECTOR - EXAMPLES  ".center(68) + "█")
    print("█" + " "*68 + "█")
    print("█"*70)

    # Run all examples
    example_1_basic_usage()
    example_2_detailed_analysis()
    example_3_batch_processing()
    example_4_real_world_phishing()
    example_5_legitimate_emails()

    print("\n" + "="*70)
    print("All examples completed!")
    print("="*70)
    print("\nKey Takeaways:")
    print("• Always verify sender email addresses")
    print("• Be suspicious of urgency and pressure tactics")
    print("• Never click links from unexpected emails")
    print("• Verify requests through official channels")
    print("• When in doubt, check with IT/security team")
    print("="*70 + "\n")
