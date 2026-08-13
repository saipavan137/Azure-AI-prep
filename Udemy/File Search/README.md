# Azure AI Agent File Search Examples

This folder contains Python examples demonstrating how to use the **File Search** tool with Azure AI Agents (Microsoft Foundry SDK). These examples teach you **Retrieval-Augmented Generation (RAG)** - a core methodology for augmenting AI agents with custom knowledge from your documents. File Search enables agents to search through your documents and provide answers grounded in your data.

## What is File Search?

File Search is a tool that allows Azure AI Agents to:
- Upload and index documents (PDF, DOCX, TXT, JSON, Markdown, code files, etc.)
- Create vector stores for semantic search and keyword search
- Query documents intelligently during conversations
- Provide answers grounded in your uploaded content
- Maintain control over your data in your own Azure storage
- **Enable end-users to upload files dynamically during conversations** 🔥

**Key Benefits:**
- ✅ Supports multiple file formats (PDF, DOCX, TXT, JSON, code, etc.)
- ✅ Hybrid search (semantic + keyword matching)
- ✅ Scalable (up to 10,000 files per vector store)
- ✅ Supports both developer-uploaded AND user-uploaded files
- ✅ Learn both static (pre-loaded) and dynamic (user-uploaded) RAG patterns
- ✅ Microsoft-managed infrastructure for learning (Basic setup)

## Two Scenarios Covered Here

### 1. Create Agent with File Search (Pre-loaded Files)
**File**: `1_create_agent_with_file_search.py`

**Use Case**: Build a knowledge-base agent with static reference material
- Developer uploads files to the agent's vector store
- Files are available to ALL conversations with that agent
- Great for product documentation, FAQs, or recipe collections
- Shows full workflow: file upload → vector store creation → agent creation → conversation

### 2. User-Uploaded Files During Conversation
**File**: `2_user_uploads_file_in_conversation.py`

**Use Case**: Personalized assistance where users bring their own data
- End-user uploads a file in the middle of a conversation
- Conversation creates its own vector store automatically
- Agent searches BOTH agent files AND user-uploaded files simultaneously
- Files are scoped only to that specific conversation

**Powerful Pattern**: Your agent becomes a personalized agent that can work with each user's unique data!

## Prerequisites

Before running these examples, you need:

1. **Microsoft Foundry Project** with:
   - A deployed model (e.g., GPT-4, GPT-4o, GPT-3.5-turbo)

2. **Azure Permissions:**
   - **Azure AI Developer** role to create projects and agents

3. **Python 3.8+** installed on your system

4. **Azure Authentication** configured (Azure CLI login)

## About Basic Setup

These examples use **Basic Setup**, where Microsoft Foundry manages the storage and indexing infrastructure for you. This is ideal for learning and prototyping. For production use with your own data storage and compliance requirements, you would use **Standard Setup**. See [Agent Environment Setup Documentation](https://learn.microsoft.com/azure/foundry/agents/environment-setup) for details on both options.

## Files in This Folder

| File | Description |
|------|-------------|
| `1_create_agent_with_file_search.py` | Creates a new agent with file search, uploads recipes.json, creates a vector store, and demonstrates agent conversations |
| `2_user_uploads_file_in_conversation.py` | Simulates an existing agent where a user uploads faq.json mid-conversation and asks questions about it |
| `recipes.json` | Sample data file containing recipe information for file search |
| `requirements.txt` | Python package dependencies |
| `sample.env` | Template for environment variables (copy to `.env`) |
| `README.md` | This file - setup and usage instructions |

## Setup Instructions


### Windows (PowerShell)

1. **Open PowerShell**

2. **Navigate to the example folder:**
   ```powershell
   cd <path-to-this-folder>
   ```
   Replace `<path-to-this-folder>` with the full path to where these examples are located.

3. **Create and activate a Python virtual environment:**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
   
   *If you get an execution policy error:*
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```

4. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

5. **Configure environment variables:**
   ```powershell
   copy sample.env .env
   notepad .env
   ```
   
   Edit `.env` with your Azure details:
   ```env
   FOUNDRY_PROJECT_ENDPOINT=https://your-resource.ai.azure.com/api/projects/your-project
   MODEL_DEPLOYMENT_NAME=gpt-4
   ```

6. **Authenticate with Azure:**
   ```powershell
   az login
   ```

### Mac/Linux (Bash)

1. **Open Terminal**

2. **Navigate to the example folder:**
   ```bash
   cd <path-to-this-folder>
   ```
   Replace `<path-to-this-folder>` with the full path to where these examples are located.

3. **Create and activate a Python virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure environment variables:**
   ```bash
   cp sample.env .env
   nano .env
   ```
   
   Edit `.env` with your Azure details:
   ```env
   FOUNDRY_PROJECT_ENDPOINT=https://your-resource.ai.azure.com/api/projects/your-project
   MODEL_DEPLOYMENT_NAME=gpt-4
   ```

6. **Authenticate with Azure:**
   ```bash
   az login
   ```

## Running the Examples

### Example 1: Create Agent with File Search

This demonstrates the full workflow of creating an agent, uploading files to a vector store, and using file search in conversations.

**What it does:**
- Creates a vector store and indexes the file using Azure AI Search
- Uploads `recipes.json` to Microsoft Managed vector store
- Creates an agent with file search tool enabled
- Demonstrates a conversation querying the uploaded recipes
- Cleans up resources (agent and vector store)

**Windows (PowerShell):**
```powershell
python 1_create_agent_with_file_search.py
```

**Mac/Linux (Bash):**
```bash
python3 1_create_agent_with_file_search.py
```

**Expected Output:**
- Agent created with file search tool
- Vector store created and file indexed
- Response from agent answering a query based on the recipes file

---

### Example 2: User Uploads File in Conversation

This demonstrates how a user can upload a file dynamically during an existing conversation, and the agent searches both the pre-loaded agent files and the user-uploaded file.

**What it does:**
- Gets an existing agent
- Creates a conversation with a first question (without file search)
- User "uploads" `faq.json` during the conversation
- Agent answers a second question using file search on BOTH the pre-loaded files AND the newly uploaded file
- Shows how conversation-specific vector stores work

**Windows (PowerShell):**
```powershell
python 2_user_uploads_file_in_conversation.py
```

**Mac/Linux (Bash):**
```bash
python3 2_user_uploads_file_in_conversation.py
```

**Expected Output:**
- Agent retrieved by name
- Conversation created
- Response to initial question
- Vector store created for user upload
- Response to second question using file search on both vector stores

**Key Concept:** When a user attaches a file, the system creates a **conversation-specific vector store** separate from the agent's vector store. File search queries BOTH simultaneously!

## How File Search Works

### Architecture: Agent vs. Conversation Vector Stores

```
Example 1: Agent with Pre-loaded Files
─────────────────────────────────────
    recipes.json
         │
         ▼
   ┌──────────────────┐
   │  Vector Store    │ (Agent-level)
   │  (Indexed Files) │
   └────────┬─────────┘
            │
            ├─────────────┐
            │             │
       Conversation 1  Conversation 2
       (both can       (both can
        search)        search)


Example 2: User Upload in Conversation
────────────────────────────────────────
Agent Vector Store          Conversation Vector Store
(Pre-loaded)                (User-uploaded)
┌──────────────┐            ┌──────────────┐
│ recipes.json │            │  faq.json    │
└──────┬───────┘            └──────┬───────┘
       │                            │
       └────────────┬───────────────┘
                    │
              File Search Tool
              (queries both)
```

### Two Patterns

**Pattern 1: Agent-Driven (Scenario 1)**
- Files are uploaded to the agent's vector store
- All conversations with that agent can search those files
- Great for static knowledge bases (product docs, FAQs)
- Files are stable and reusable

**Pattern 2: Conversation-Driven (Scenario 2)**
- User uploads files mid-conversation
- Conversation creates its own vector store
- File search queries BOTH agent + conversation vector stores
- Perfect for personalized/dynamic scenarios

### Query Processing

When file search executes:
1. **Rewrite** your query to optimize it for search
2. **Parallel search** across all available vector stores
3. **Hybrid matching** using both keyword and semantic search
4. **Rerank** results by relevance
5. **Return** top chunks to the model for grounding

### Default Settings

| Setting | Value |
|---------|-------|
| Chunk size | 800 tokens |
| Chunk overlap | 400 tokens |
| Embedding model | text-embedding-3-large (256 dimensions) |
| Max chunks in context | 20 |
| Max files per vector store | 10,000 |
| Max file size | 512 MB |

### Supported File Types

Text formats: `.txt`, `.md`, `.json`, `.csv`  
Documents: `.pdf`, `.docx`, `.doc`, `.html`  
Code: `.py`, `.js`, `.ts`, `.java`, `.cpp`, `.cs`, `.rb`, `.go`, `.php`  
Other: `.pptx`, `.tex`

## Troubleshooting

### Authentication Errors

**Error**: `401 Unauthorized` or `AuthenticationError`

**Causes**:
- Azure CLI not authenticated or token expired
- Azure user doesn't have "AI Developer" role in project
- AZURE_SUBSCRIPTION_ID environment variable not set

**Solutions**:
```powershell
# Windows - Run Azure login again
az login

# Verify you have the correct role
az role assignment list --subscription $env:AZURE_SUBSCRIPTION_ID
```

```bash
# Mac/Linux - Run Azure login again
az login

# Verify you have the correct role
az role assignment list --subscription $AZURE_SUBSCRIPTION_ID
```

---

### Permission Errors

**Error**: `403 Forbidden` or `Insufficient permissions`

**Causes**:
- Missing **Storage Blob Data Contributor** role
- Missing **Azure AI Owner** role on Foundry resource
- Service principal doesn't have required permissions

**Solutions**:
1. Go to [Azure Portal](https://portal.azure.com)
2. Navigate to your Foundry resource
3. Select **Access Control (IAM)**
4. Verify you have both required roles assigned
5. If missing, ask your Azure admin to assign them

---

### Vector Store Not Found

**Error**: `ResourceNotFoundError` when accessing vector store or agent

**Causes**:
- Vector store was auto-deleted after expiration (7-day default for conversation stores)
- Vector store ID is incorrect in script
- Vector store in different subscription/resource group
- Agent name or ID is wrong

**Solutions**:
```powershell
# Windows - Recreate the vector store and re-upload files
python 1_create_agent_with_file_search.py
```

```bash
# Mac/Linux - Recreate the vector store and re-upload files
python3 1_create_agent_with_file_search.py
```

---

### File Upload Timeout or Failures

**Error**: `TimeoutError` or upload hangs during file indexing

**Causes**:
- File is very large (> 100 MB)
- Network connection is slow or unstable
- Azure AI Search service is under heavy load
- File format is not supported or encoding is incorrect

**Solutions**:
- Wait and retry (services may be temporarily overloaded)
- Split large files into smaller chunks
- Verify file is UTF-8 encoded if plain text
- Check that file format is in the supported list (PDF, DOCX, TXT, JSON, etc.)
- Increase wait time in script (change `time.sleep()` values)

---

### File Search Returns Empty or Irrelevant Results

**Error**: Query completes but returns no relevant content

**Causes**:
- File not fully indexed yet (indexing takes 10-30 seconds)
- Query doesn't match file content or too vague
- File encoding is not UTF-8
- File format not properly supported
- Query terms are too specific or don't exist in file

**Solutions**:
```powershell
# Wait longer for indexing to complete
Start-Sleep -Seconds 30

# Then run queries with more general terms
python 2_user_uploads_file_in_conversation.py

```bash
# Wait longer for indexing to complete
sleep 30

# Then run queries with more general terms
python3 2_user_uploads_file_in_conversation.py
```

Try rephrasing your query to match content in the file. For example:
- ❌ Too specific: "What is the GPT-4-turbo pricing in USD per 1000 tokens?"
- ✅ Better: "pricing" or "GPT-4"

---

### Agent Creation or Configuration Issues

**Error**: Error creating agent or agent has no tools

**Causes**:
- Vector store not yet ready (still indexing)
- Invalid model deployment name
- Agent name conflicts with existing agent
- Missing or malformed tool configuration

**Solutions**:
```powershell
# Windows - Wait for vector store to be ready, then retry
Start-Sleep -Seconds 30
python 1_create_agent_with_file_search.py
```

```bash
# Mac/Linux - Wait for vector store to be ready, then retry
sleep 30
python3 1_create_agent_with_file_search.py
```

Verify in `.env`:
- `MODEL_DEPLOYMENT_NAME` exists in your Foundry project
- `FOUNDRY_PROJECT_ENDPOINT` is correct

---

### Responses API Error: "Not allowed when agent is specified"

**Error**: `400 BadRequestError: "Not allowed when agent is specified"`

**Causes**:
- Passing `tools` parameter AND agent reference in same `responses.create()` call
- Mixing two different response patterns in one call


---

### Getting Help

For issues not covered above:
- Check the `.env` file configuration (endpoint, model name, credentials)
- Verify Azure CLI authentication: `az account show`
- Check Azure Portal for service health and regional availability
- Review error messages carefully - they often contain the root cause



### Key Concepts

| Concept | Explanation |
|---------|-------------|
| **Agent Vector Store** | Static files uploaded once, reusable across all conversations with the agent |
| **Conversation Vector Store** | Dynamic files uploaded mid-conversation, scoped only to that conversation |
| **File Search Tool** | Tool that queries both agent + conversation vector stores simultaneously |
| **Hybrid Search** | Combines keyword matching + semantic (embedding-based) search |
| **Chunking** | Files split into ~800-token chunks with 400-token overlap for context |
| **Indexing** | Process of converting files to embeddings and making them searchable |

### Supported File Types

**Documents**: `.pdf`, `.docx`, `.doc`, `.txt`, `.md`  
**Data Formats**: `.json`, `.csv`  
**Code**: `.py`, `.js`, `.ts`, `.java`, `.cpp`, `.cs`, `.rb`, `.php`, `.go`  
**Other**: `.pptx`, `.html`, `.tex`  

*Note: Text files must be UTF-8, UTF-16, or ASCII encoded*

### Resource Limits

- **Max files per vector store**: 10,000
- **Max file size**: 512 MB
- **Max tokens per file**: 5,000,000
- **Default expiration**: 7 days for conversation vector stores
- **Chunk size**: 800 tokens (with 400-token overlap)

### Related Resources

- **[Azure AI Foundry Documentation Hub](https://learn.microsoft.com/azure/foundry/)**
- **[Azure AI Projects SDK Reference](https://learn.microsoft.com/python/api/overview/azure/ai-projects-readme)**
- **[GitHub Samples](https://github.com/Azure/azure-sdk-for-python/tree/main/sdk/ai/azure-ai-projects/samples/agents)**


## Deactivating the Virtual Environment

When you're done working with these examples, deactivate the virtual environment:

**Windows:**
```powershell
deactivate
```

**Mac/Linux:**
```bash
deactivate
```

---

**Happy coding!** 🚀
