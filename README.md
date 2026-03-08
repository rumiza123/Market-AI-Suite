# Market_AI_Suite

**Market_AI_Suite** is an intelligent **AI-powered sales and marketing platform** that transforms traditional marketing workflows into a **data-driven experience**.
Powered by **Groq’s LLaMA 3.3 70B model**, the platform generates **marketing campaigns, sales pitches, and lead analysis in real time**, helping teams create high-impact strategies instantly.

#  Key Features

### Campaign Hub
Generate complete marketing campaign strategies including:
* Target audience analysis
* Content pillars
* High-converting ad copy
* Campaign messaging frameworks

### Pitch Crafter
Create **personalized and persuasive sales pitches** tailored to:
* Prospect pain points
* Industry type
* Decision-maker roles

### Lead Intelligence
Analyze and qualify leads using the **BANT framework**:
* Budget
* Authority
* Need
* Timeline

AI predicts **lead quality and conversion potential**.
###Ultra-Fast AI Responses
Built on **Groq’s LPU™ Inference Engine** for **near-instant AI output**.
### Modern UI
A sleek **glassmorphism dark-mode interface** built with **Tailwind CSS** and **Lucide icons**.

#  Tech Stack
**Backend**
* Python
* Flask
**AI Engine**
* Groq Cloud API (LLaMA 3.3 70B Versatile)
**Frontend**
* HTML5
* Tailwind CSS
* JavaScript (ES6+)
**Other Tools**
* python-dotenv for secure environment variables
* Lucide Icons
# Quick Start
## Prerequisites
* Python **3.8+**
* Groq Cloud **API Key**

## Installation
### 1️.Clone the Repository

```bash
git clone https://github.com/your-username/marketai-suite.git
cd marketai-suite
```
### 2️.Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```
Activate it:
**Windows**

```bash
venv\Scripts\activate
```
**Mac / Linux**

```bash
source venv/bin/activate
```
### 3️.Install Dependencies

```bash
pip install flask groq python-dotenv
```
### 4️.Configure Environment Variables

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
```
### 5️.Run the Application

```bash
python app.py
```
Open your browser and visit:

```
http://127.0.0.1:5000
```
#  Project Structure

```
marketai-suite
│
├── app.py
├── templates
│   └── index.html
├── static
│   ├── css
│   └── js
├── .env
├── requirements.txt
└── README.md
```
# Environment Variables

| Variable     | Description            |
| ------------ | ---------------------- |
| GROQ_API_KEY | API key for Groq Cloud |

# Future Improvements

* CRM integrations
* Email campaign automation
* Marketing analytics dashboard
* Multi-model AI support
* User authentication

