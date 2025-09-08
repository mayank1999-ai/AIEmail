# 🚀 Deployment Guide

This guide will help you deploy the AI Email Subject Line Generator to various platforms.

## 📋 Prerequisites

- Git installed on your system
- GitHub account
- Docker (optional, for containerized deployment)
- OpenAI API key

## 🔧 GitHub Setup

### 1. Create a New Repository on GitHub

1. Go to [GitHub](https://github.com) and sign in
2. Click the "+" icon in the top right corner
3. Select "New repository"
4. Name your repository: `ai-email-subject-generator`
5. Add a description: "AI-powered email subject line generator using Streamlit and OpenAI"
6. Make it public or private (your choice)
7. **Do NOT** initialize with README, .gitignore, or license (we already have these)
8. Click "Create repository"

### 2. Connect Local Repository to GitHub

```bash
# Add the remote repository
git remote add origin https://github.com/YOUR_USERNAME/ai-email-subject-generator.git

# Push your code to GitHub
git branch -M main
git push -u origin main
```

### 3. Set Up Environment Variables

In your GitHub repository:
1. Go to Settings → Secrets and variables → Actions
2. Add the following secrets:
   - `OPENAI_API_KEY`: Your OpenAI API key
   - `DOCKER_USERNAME`: Your Docker Hub username (if using Docker)
   - `DOCKER_PASSWORD`: Your Docker Hub password (if using Docker)

## 🐳 Docker Deployment

### Local Docker Testing

```bash
# Build the Docker image
docker build -t ai-email-generator .

# Run the container
docker run -p 8501:8501 --env-file .env ai-email-generator
```

### Docker Compose

```bash
# Start the application
docker-compose up --build

# Run in background
docker-compose up -d --build

# Stop the application
docker-compose down
```

## ☁️ Cloud Deployment Options

### 1. Streamlit Cloud (Easiest)

1. Go to [Streamlit Cloud](https://share.streamlit.io/)
2. Connect your GitHub account
3. Select your repository
4. Add your `OPENAI_API_KEY` as a secret
5. Deploy!

### 2. Heroku

1. Install [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli)
2. Login to Heroku: `heroku login`
3. Create a new app: `heroku create your-app-name`
4. Set environment variables:
   ```bash
   heroku config:set OPENAI_API_KEY=your_api_key_here
   ```
5. Deploy: `git push heroku main`

### 3. Railway

1. Go to [Railway](https://railway.app/)
2. Connect your GitHub account
3. Select your repository
4. Add environment variables in the dashboard
5. Deploy automatically

### 4. Render

1. Go to [Render](https://render.com/)
2. Connect your GitHub account
3. Create a new Web Service
4. Select your repository
5. Add environment variables
6. Deploy

## 🔒 Security Considerations

- Never commit your `.env` file to version control
- Use environment variables for sensitive data
- Enable HTTPS in production
- Consider using secrets management services for production

## 📊 Monitoring and Logs

### Health Checks

The application includes health checks at:
- `http://localhost:8501/_stcore/health`

### Logs

For Docker deployments:
```bash
# View logs
docker-compose logs -f

# View logs for specific service
docker-compose logs -f ai-email-generator
```

## 🚨 Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   # Find and kill the process using port 8501
   lsof -ti:8501 | xargs kill -9
   ```

2. **Docker build fails**
   ```bash
   # Clean Docker cache
   docker system prune -a
   ```

3. **Environment variables not loading**
   - Check `.env` file format
   - Ensure no spaces around `=`
   - Restart the application

### Getting Help

- Check the application logs
- Verify environment variables are set correctly
- Ensure all dependencies are installed
- Check network connectivity for API calls

## 📈 Performance Optimization

### For Production

1. **Use a reverse proxy** (nginx configuration included)
2. **Enable caching** for static assets
3. **Use a CDN** for better performance
4. **Monitor resource usage**
5. **Set up proper logging**

### Scaling

- Use Docker Swarm or Kubernetes for horizontal scaling
- Implement load balancing
- Use Redis for session management
- Consider using a message queue for heavy processing

## 🔄 CI/CD Pipeline

The repository includes GitHub Actions workflow that:
- Runs tests on multiple Python versions
- Builds and pushes Docker images
- Deploys to production (configurable)

To enable:
1. Set up the required secrets in GitHub
2. Push to the main branch
3. Monitor the Actions tab for deployment status

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

**Happy Deploying! 🎉**
