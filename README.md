# Hello OpenAI
A simple project that demonstrates Chat Completion using Azure OpenAI.

## 🚀 Getting Started

### Prerequisites

- **Python 3.12+** (Required)
- **Azure Subscription** (For Azure AI services)
- **VS Code** (Recommended IDE)

### Installation

1. **Clone the repository:**
```PowerShell
git clone https://github.com/ajafry/hello-openai.git
cd ai-agents-workshop
```

2. **Create a virtual environment:**
```PowerShell
python -m venv .venv
.venv\Scripts\activate
```

3. **Install dependencies:**
```PowerShell
pip install -r requirements.txt
```

4. **Set up environment variables:**
```PowerShell
copy .env.example .env
```

5. **Configure your `.env` file with your credentials** (see setup guide below)

## ⚙️ Environment Setup

### Required Environment Variables

Create a `.env` file in the root directory with the following variables:

```env
# Azure OpenAI Configuration
AZURE_OPENAI_ENDPOINT=your_azure_openai_endpoint
AZURE_OPENAI_DEPLOYMENT_NAME=your_deployment_name
AZURE_OPENAI_API_VERSION=2024-12-01-preview
AZURE_OPENAI_API_KEY=your_azure_openai_api_key

### Authentication Setup

This project is using **API key authentication**, which is less secure and it is advisable that you utilize **keyless authentication** with Entra ID (formerly known as Azure AD)