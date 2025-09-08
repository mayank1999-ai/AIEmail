# 📧 AI Email Subject Line Generator

A powerful Streamlit application that uses AI to generate engaging and effective email subject lines based on your email content. Perfect for marketers, sales teams, and anyone looking to improve their email open rates.

## ✨ Features

- **🤖 AI-Powered Generation**: Uses OpenAI's GPT models to create compelling subject lines
- **🎯 Customizable Options**: Choose tone, industry context, and number of options
- **📊 Smart Analysis**: Get detailed metrics and analysis for each subject line
- **💾 Export Functionality**: Download results as text or CSV files
- **🎨 Modern UI**: Beautiful, responsive interface with intuitive design
- **📈 Performance Metrics**: Character count, word count, and estimated open rates
- **🚫 Spam Detection**: Identifies potential spam trigger words
- **🔄 Multiple Formats**: Generate questions, statements, urgency-based, and benefit-focused subject lines

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher (or Docker)
- OpenAI API key

### Installation Options

#### Option 1: Docker (Recommended)

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ai-email-subject-generator.git
   cd ai-email-subject-generator
   ```

2. **Set up environment variables**
   ```bash
   # Copy the example file
   cp env_example.txt .env
   
   # Edit .env and add your API key
   OPENAI_API_KEY=your_actual_api_key_here
   ```

3. **Run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

4. **Access the application**
   - Open your browser to `http://localhost:8501`

#### Option 2: Local Python Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ai-email-subject-generator.git
   cd ai-email-subject-generator
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your OpenAI API key**
   ```bash
   # Copy the example file
   cp env_example.txt .env
   
   # Edit .env and add your API key
   OPENAI_API_KEY=your_actual_api_key_here
   ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

6. **Open your browser**
   - The app will automatically open at `http://localhost:8501`

## 📖 How to Use

### 1. **Enter Your Email Content**
   - Paste your email content in the main text area
   - The AI will analyze this content to generate relevant subject lines

### 2. **Configure Options**
   - **Tone**: Choose from Professional, Casual, Friendly, Urgent, Informative, or Persuasive
   - **Industry**: Select your industry for more relevant context
   - **Number of Options**: Generate 3-10 subject line variations

### 3. **Generate Subject Lines**
   - Click the "Generate Subject Lines" button
   - Wait for the AI to process your content

### 4. **Review and Analyze**
   - Each subject line comes with detailed analysis
   - View character count, word count, and estimated open rates
   - Check for spam trigger words and other metrics

### 5. **Export Results**
   - Copy individual subject lines
   - Download all results as text or CSV files

## 🎯 Best Practices

### For Better Subject Lines:
- **Keep it under 50 characters** when possible
- **Use questions** to create curiosity
- **Include numbers** when relevant
- **Personalize** when possible
- **Avoid spam trigger words**
- **Test different approaches**

### Content Tips:
- Provide detailed email content for better results
- Include the main value proposition
- Mention any specific offers or deadlines
- Consider your target audience

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Required
OPENAI_API_KEY=your_openai_api_key_here

# Optional
OPENAI_MODEL=gpt-4  # Defaults to gpt-3.5-turbo
```

### Available Models

- `gpt-3.5-turbo` (default) - Fast and cost-effective
- `gpt-4` - More advanced, higher cost
- `gpt-4-turbo` - Latest model with improved performance

## 📊 Analysis Features

The app provides comprehensive analysis for each generated subject line:

- **Character Count**: Length analysis
- **Word Count**: Word density
- **Question Detection**: Identifies question-based subject lines
- **Number Detection**: Finds subject lines with numbers
- **Emoji Detection**: Identifies emoji usage
- **Spam Word Check**: Flags potential spam trigger words
- **Open Rate Estimation**: Predicts likely open rates

## 🛠️ Technical Details

### Dependencies

- **Streamlit**: Web application framework
- **OpenAI**: AI model integration
- **python-dotenv**: Environment variable management
- **pandas**: Data manipulation and export
- **numpy**: Numerical operations

### File Structure

```
AiEmail/
├── app.py              # Main application file
├── requirements.txt    # Python dependencies
├── env_example.txt     # Environment variables template
├── README.md          # This file
└── .env               # Your environment variables (create this)
```

## 🔒 Security

- API keys are handled securely through environment variables
- No data is stored permanently
- All processing happens in memory
- Use HTTPS in production environments

## 🚀 Deployment

### Local Development
```bash
streamlit run app.py
```

### Docker Deployment

#### Using Docker Compose (Recommended)
```bash
# Build and run
docker-compose up --build

# Run in background
docker-compose up -d --build

# Stop the application
docker-compose down
```

#### Using Docker directly
```bash
# Build the image
docker build -t ai-email-generator .

# Run the container
docker run -p 8501:8501 --env-file .env ai-email-generator
```

### Production Deployment

#### Streamlit Cloud
1. Push your code to GitHub
2. Connect your repository to Streamlit Cloud
3. Add your `OPENAI_API_KEY` as a secret
4. Deploy

#### Heroku
1. Create a `Procfile`:
   ```
   web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
   ```
2. Add your environment variables in Heroku dashboard
3. Deploy using Heroku CLI or GitHub integration

#### Docker Production
```bash
# Build production image
docker build -t ai-email-generator:latest .

# Run with production settings
docker run -d \
  --name ai-email-generator \
  -p 8501:8501 \
  --env-file .env \
  --restart unless-stopped \
  ai-email-generator:latest
```

#### Kubernetes
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ai-email-generator
spec:
  replicas: 2
  selector:
    matchLabels:
      app: ai-email-generator
  template:
    metadata:
      labels:
        app: ai-email-generator
    spec:
      containers:
      - name: ai-email-generator
        image: ai-email-generator:latest
        ports:
        - containerPort: 8501
        env:
        - name: OPENAI_API_KEY
          valueFrom:
            secretKeyRef:
              name: openai-secret
              key: api-key
---
apiVersion: v1
kind: Service
metadata:
  name: ai-email-generator-service
spec:
  selector:
    app: ai-email-generator
  ports:
  - port: 80
    targetPort: 8501
  type: LoadBalancer
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🆘 Support

If you encounter any issues:

1. Check that your OpenAI API key is valid
2. Ensure you have sufficient API credits
3. Verify all dependencies are installed
4. Check the console for error messages

## 🔮 Future Enhancements

- [ ] A/B testing functionality
- [ ] Integration with email marketing platforms
- [ ] Advanced analytics dashboard
- [ ] Custom prompt templates
- [ ] Multi-language support
- [ ] Subject line performance tracking

---

**Made with ❤️ using Streamlit and OpenAI**

*Transform your email marketing with AI-powered subject lines!*

