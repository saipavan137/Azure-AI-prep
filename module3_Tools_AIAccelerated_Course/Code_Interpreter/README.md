# Code Interpreter with Azure AI Agents

This folder demonstrates how to use the **Code Interpreter** tool with Azure AI Agents in code. Code Interpreter allows an agent to write and execute Python code in a sandboxed environment at runtime — enabling it to solve math problems, analyze data, generate visualizations, and produce downloadable files on the fly.

---

## ✅ Prerequisites

Before running any of the samples in this folder, make sure you have the following in place:

- **Python 3.9+** installed — [Download Python](https://www.python.org/downloads/)
- **Azure CLI** installed and authenticated — [Install Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
- **An Microsoft Foundry project** with an active model deployment (e.g., `gpt-4o`)
- **Contributor or Owner role** on the Microsoft Foundry project (required for `DefaultAzureCredential` to work)

---

## 📁 Folder Contents

| File | Description |
|---|---|
| `01_MathWithCodeInterpreter.py` | Agent uses Code Interpreter to solve a math problem and show its work |
| `02_DataAnalysisWithCodeInterpreter.py` | Agent uploads a CSV file and performs data analysis using Code Interpreter |
| `03_CreateChartsWithCodeInterpreter.py` | Agent generates a bar chart from CSV data and downloads the resulting file |
| `sales_and_reviews.csv` | Sample dataset used by the data analysis and chart samples |
| `requirements.txt` | Python dependencies for all samples in this folder |
| `sample.env` | Template for environment variables — copy this to `.env` and fill in your values |

---

## ⚙️ Setup

### 1. Copy and Populate the `.env` File

Copy `sample.env` to a new file named `.env` in this folder and fill in your Microsoft Foundry values:

```bash
cp sample.env .env
```

Then open `.env` and populate the following variables:

```env
PROJECT_ENDPOINT=https://<resource_name>.ai.azure.com/api/projects/<project_name>
AGENT_NAME=MyCodeInterpreterAgent
AI_MODEL_DEPLOYMENT=gpt-4o
```

> **Where to find these values:**
> - `PROJECT_ENDPOINT` — Found in your Microsoft Foundry project overview page. Format: `https://<resource>.ai.azure.com/api/projects/<project>`
> - `AGENT_NAME` — A name of your choice for the agent that will be created
> - `AI_MODEL_DEPLOYMENT` — The name of your deployed model (e.g., `gpt-4o`)

---

### 2. Authenticate with Azure

These samples use `DefaultAzureCredential` for authentication. Make sure you are logged in to the Azure CLI before running any script:

```bash
az login
```

---

### 3. Set Up a Python Virtual Environment

#### 🪟 Windows (PowerShell)

```powershell
# Navigate to this folder
cd "path\to\Code_Interpreter"

# Create a virtual environment
python -m venv .venv

# Activate the virtual environment
.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

> **Note:** If you receive a script execution policy error, run the following command first:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

#### 🍎🐧 Mac / Linux (Bash)

```bash
# Navigate to this folder
cd path/to/Code_Interpreter

# Create a virtual environment
python3 -m venv .venv

# Activate the virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## 🚀 Running the Samples

### 01 — Math with Code Interpreter

**File:** `01_MathWithCodeInterpreter.py`

This sample creates an Azure AI Agent with the `CodeInterpreterTool` attached and asks it to solve a multiplication problem (`54321 * 12345`). The agent writes and runs Python code to calculate the answer and returns both the result and the code it used.

**What it demonstrates:**
- Creating an agent with `CodeInterpreterTool`
- Sending a prompt that requires computation
- Parsing and printing the agent's text response

```powershell
# Windows
python 01_MathWithCodeInterpreter.py
```

```bash
# Mac / Linux
python3 01_MathWithCodeInterpreter.py
```

---

### 02 — Data Analysis with Code Interpreter

**File:** `02_DataAnalysisWithCodeInterpreter.py`

This sample uploads `sales_and_reviews.csv` to the agent's Code Interpreter container, then asks the agent to analyze Frankie's Bakery's sales and reviews data to identify the most valuable product and explain why.

**What it demonstrates:**
- Uploading a file to the Code Interpreter tool using `AutoCodeInterpreterToolParam`
- Asking a natural language analytical question over structured data
- Receiving a detailed, code-driven analysis response

```powershell
# Windows
python 02_DataAnalysisWithCodeInterpreter.py
```

```bash
# Mac / Linux
python3 02_DataAnalysisWithCodeInterpreter.py
```

---

### 03 — Create Charts with Code Interpreter

**File:** `03_CreateChartsWithCodeInterpreter.py`

This sample uploads `sales_and_reviews.csv` and asks the agent to create a bar chart showing revenue by product. The agent generates the chart as a file inside its sandbox, and the script extracts the file reference from the response annotations and downloads it to the local folder.

**What it demonstrates:**
- Using Code Interpreter to generate image files (charts)
- Extracting `container_file_citation` annotations from the agent response
- Downloading a generated file from the agent's container to your local machine

```powershell
# Windows
python 03_CreateChartsWithCodeInterpreter.py
```

```bash
# Mac / Linux
python3 03_CreateChartsWithCodeInterpreter.py
```

> After running, the generated chart image will be saved in this folder alongside the script.

---

## 📦 Dependencies

All dependencies are listed in `requirements.txt`:

```
azure-ai-projects
azure-identity
python-dotenv
```

These are installed when you run `pip install -r requirements.txt` inside your activated virtual environment.
