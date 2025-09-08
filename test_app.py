#!/usr/bin/env python3
"""
Test script for AI Email Subject Line Generator
This script tests basic functionality without requiring an OpenAI API key
"""

import sys
import os

def test_imports():
    """Test if all required packages can be imported"""
    print("🔍 Testing imports...")
    
    try:
        import streamlit
        print("✅ Streamlit imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import Streamlit: {e}")
        return False
    
    try:
        import openai
        print("✅ OpenAI imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import OpenAI: {e}")
        return False
    
    try:
        from dotenv import load_dotenv
        print("✅ python-dotenv imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import python-dotenv: {e}")
        return False
    
    try:
        import pandas
        print("✅ Pandas imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import Pandas: {e}")
        return False
    
    try:
        import numpy
        print("✅ NumPy imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import NumPy: {e}")
        return False
    
    return True

def test_environment():
    """Test environment setup"""
    print("\n🔍 Testing environment...")
    
    # Check if .env file exists
    if os.path.exists('.env'):
        print("✅ .env file found")
    else:
        print("⚠️  .env file not found (you can create one from env_example.txt)")
    
    # Check if env_example.txt exists
    if os.path.exists('env_example.txt'):
        print("✅ env_example.txt found")
    else:
        print("❌ env_example.txt not found")
        return False
    
    return True

def test_app_file():
    """Test if main app file exists and is readable"""
    print("\n🔍 Testing app file...")
    
    if os.path.exists('app.py'):
        print("✅ app.py found")
        
        # Try to read the file
        try:
            with open('app.py', 'r', encoding='utf-8') as f:
                content = f.read()
                if 'streamlit' in content.lower():
                    print("✅ app.py contains Streamlit code")
                else:
                    print("⚠️  app.py doesn't seem to contain Streamlit code")
        except Exception as e:
            print(f"❌ Error reading app.py: {e}")
            return False
    else:
        print("❌ app.py not found")
        return False
    
    return True

def test_requirements():
    """Test if requirements.txt exists"""
    print("\n🔍 Testing requirements...")
    
    if os.path.exists('requirements.txt'):
        print("✅ requirements.txt found")
        
        # Check if it contains required packages
        try:
            with open('requirements.txt', 'r') as f:
                content = f.read()
                required_packages = ['streamlit', 'openai', 'python-dotenv']
                missing_packages = []
                
                for package in required_packages:
                    if package not in content:
                        missing_packages.append(package)
                
                if missing_packages:
                    print(f"⚠️  Missing packages in requirements.txt: {missing_packages}")
                else:
                    print("✅ All required packages found in requirements.txt")
        except Exception as e:
            print(f"❌ Error reading requirements.txt: {e}")
            return False
    else:
        print("❌ requirements.txt not found")
        return False
    
    return True

def generate_sample_data():
    """Generate sample email content for testing"""
    print("\n📝 Generating sample data...")
    
    sample_emails = [
        {
            "title": "Product Launch Email",
            "content": """Hi there!

We're excited to announce the launch of our new AI-powered email marketing tool! 

This revolutionary platform helps you create compelling subject lines that drive higher open rates and engagement. With our advanced AI technology, you can generate personalized, industry-specific subject lines in seconds.

Key features:
- AI-powered subject line generation
- Industry-specific optimization
- Spam filter compliance
- Performance analytics
- Easy integration with your existing tools

Get 50% off your first month when you sign up this week!

Best regards,
The Marketing Team"""
        },
        {
            "title": "Newsletter Email",
            "content": """Hello valued subscribers!

In this week's newsletter, we're sharing the latest insights on email marketing trends and best practices.

Featured articles:
1. "10 Subject Line Mistakes That Kill Open Rates"
2. "The Psychology Behind High-Converting Email Copy"
3. "How to Segment Your Email List for Better Results"
4. "A/B Testing Strategies That Actually Work"

Plus, we've included exclusive tips from industry experts and case studies from successful campaigns.

Don't miss out on these valuable insights!

Cheers,
The Newsletter Team"""
        },
        {
            "title": "Customer Service Email",
            "content": """Dear Customer,

Thank you for reaching out to us regarding your recent order #12345.

We understand your concern about the delivery delay, and we want to assure you that we're working diligently to resolve this issue. Our logistics team has identified the problem and is expediting your shipment.

Your order is now scheduled for delivery on Friday, and we've included a 20% discount on your next purchase as a gesture of goodwill.

We sincerely apologize for any inconvenience this may have caused and appreciate your patience.

If you have any further questions, please don't hesitate to contact us.

Best regards,
Customer Service Team"""
        }
    ]
    
    # Save sample data to file
    try:
        with open('sample_emails.txt', 'w', encoding='utf-8') as f:
            f.write("Sample Email Content for Testing\n")
            f.write("=" * 50 + "\n\n")
            
            for i, email in enumerate(sample_emails, 1):
                f.write(f"Sample {i}: {email['title']}\n")
                f.write("-" * 30 + "\n")
                f.write(email['content'])
                f.write("\n\n" + "=" * 50 + "\n\n")
        
        print("✅ Sample email data saved to 'sample_emails.txt'")
        return True
    except Exception as e:
        print(f"❌ Error saving sample data: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 AI Email Subject Line Generator - Installation Test")
    print("=" * 60)
    
    tests = [
        test_imports,
        test_environment,
        test_app_file,
        test_requirements,
        generate_sample_data
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 60)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Your installation is ready.")
        print("\n📋 Next steps:")
        print("1. Create a .env file with your OpenAI API key")
        print("2. Run: streamlit run app.py")
        print("3. Open your browser to http://localhost:8501")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        print("\n🔧 Troubleshooting:")
        print("1. Install missing packages: pip install -r requirements.txt")
        print("2. Check file permissions")
        print("3. Verify Python version (3.8+)")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

