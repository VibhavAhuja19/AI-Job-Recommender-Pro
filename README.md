# 🎯 AI Job Recommender Pro

<div align="center">

![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28.0-red.svg)
![Groq](https://img.shields.io/badge/Groq-LLM-orange.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-LLM-blue.svg)
![Gemni](https://img.shields.io/badge/Gemni-LLM-green.svg)
![Anthropic](https://img.shields.io/badge/Anthropic-LLM-pink.svg)
![MCP](https://img.shields.io/badge/MCP-Model%20Context%20Protocol-yellow.svg)
![Apify](https://img.shields.io/badge/Apify-Scraper-purple.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

[![Made with Love](https://img.shields.io/badge/Made%20with-❤️-red.svg)](https://github.com/yourusername)

**An AI-powered career navigator that analyzes your resume and finds the perfect job matches across multiple platforms**


</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Architecture](#-architecture)
- [Tech Stack](#-tech-stack)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [API Integration](#-api-integration)
- [Screenshots](#-screenshots)
- [Contributing](#-contributing)
- [License](#-license)
- [Contact](#-contact)
- [Acknowledgements](#-acknowledgements)

---

## 🌟 Overview

**AI Job Recommender Pro** is an intelligent career platform that leverages artificial intelligence to analyze your resume, identify skill gaps, create a personalized career roadmap, and fetch relevant job listings from top job portals including LinkedIn, Naukri, and Indeed.

### 🎯 Why Choose AI Job Recommender?

- **Save Time**: Stop manually searching through thousands of jobs
- **AI-Powered Insights**: Get professional analysis of your resume
- **Personalized Matches**: Find jobs that truly match your skills
- **Career Growth**: Receive actionable roadmap for career advancement
- **Multi-Platform**: Access jobs from multiple sources in one place

---

## ✨ Features

### 🤖 AI-Powered Resume Analysis
- **Smart Text Extraction**: Automatically extracts and parses PDF resumes
- **Professional Summary**: Generates a comprehensive summary of your profile
- **Skill Identification**: Identifies key skills, education, and experience
- **Market Comparison**: Compares your profile with market demands

### 🛠️ Skill Gap Analysis
- **Missing Skills Detection**: Identifies skills you need to acquire
- **Certification Recommendations**: Suggests relevant certifications
- **Experience Gaps**: Highlights areas needing more experience
- **Industry Trends**: Shows current market requirements

### 🗺️ Career Roadmap
- **Personalized Learning Path**: Customized skill development plan
- **Certification Timeline**: Recommended certifications with priority
- **Industry Exposure**: Suggestions for gaining relevant experience
- **Growth Strategy**: Long-term career development plan

### 🔍 Intelligent Job Search
- **Smart Keyword Extraction**: AI extracts optimal search keywords from your resume
- **Multi-Platform Search**: Searches LinkedIn, Naukri, and Indeed simultaneously
- **Real-time Results**: Live job fetching with progress tracking
- **Direct Applications**: One-click links to job applications

### 📊 Career Analytics Dashboard
- **Match Score**: See how well your profile matches market demands
- **Job Statistics**: Track active job opportunities
- **Success Metrics**: Monitor platform effectiveness

### 💡 Career Tips
- **Resume Optimization**: Tips to improve your resume
- **Interview Preparation**: AI-powered interview advice
- **Networking Strategies**: How to build professional connections
- **Continuous Learning**: Guidance on staying relevant

---

## 🏗️ Architecture

```mermaid
graph TB
    A[User Uploads Resume] --> B[Streamlit Frontend]
    B --> C[PyMuPDF Text Extraction]
    C --> D[LLM Analysis]
    D --> E[Resume Summary]
    D --> F[Skill Gaps]
    D --> G[Career Roadmap]
    G --> H[Keyword Extraction]
    H --> I[Apify Scraping]
    I --> J[LinkedIn Jobs]
    I --> K[Naukri Jobs]
    I --> L[Indeed Jobs]
    J --> M[Display Results]
    K --> M
    L --> M