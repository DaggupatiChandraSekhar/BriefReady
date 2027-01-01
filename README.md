# BriefReady

### AI-Powered Project Brief Review and Requirement Clarification

**Turn unclear client requests into clear, structured, and actionable project plans.**

BriefReady is an AI-powered project requirement analysis platform designed for freelancers and small development teams. It helps users understand client requirements before starting a project by identifying confirmed requirements, unclear statements, missing decisions, and potential contradictions.

The platform transforms an unstructured project description into a structured project brief, clarification questions, and an actionable checklist.

---

## Key Features

- **Requirement Extraction:** Identifies project objectives, deliverables, features, constraints, and deadlines from client descriptions.
- **Requirement Classification:** Categorizes findings into Confirmed, Unclear, and Missing.
- **AI-Assisted Analysis:** Uses optional Google Gemini assistance to identify additional requirement insights.
- **Project Brief Generation:** Organizes extracted information into a structured project brief.
- **Clarification Questions:** Highlights missing information that needs to be discussed with the client.
- **Actionable Checklist:** Generates useful tasks to support project planning.
- **Evidence-Based Analysis:** Connects identified requirements to the original client statements.
- **Ambiguity Detection:** Identifies vague requirements that need further clarification.
- **Contradiction Detection:** Highlights conflicting information, such as different project deadlines.
- **Input Validation:** Handles invalid, empty, and oversized requests.

---

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React, TypeScript, Vite |
| Backend | Python, FastAPI |
| NLP Engine | Python, Rule-Based NLP |
| AI Integration | Google Gemini API |
| Data Validation | Pydantic |
| Testing | unittest, pytest, Vitest |

---

## Project Architecture

```text
BriefReady/
│
├── backend/
│   ├── api/
│   ├── schemas/
│   ├── services/
│   ├── tests/
│   ├── config.py
│   └── main.py
│
├── engine/
│   ├── extractor.py
│   ├── classifier.py
│   ├── rules.py
│   ├── decision_catalog.py
│   ├── ambiguity.py
│   ├── contradiction.py
│   ├── validator.py
│   ├── generator.py
│   └── llm_client.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.ts
│
├── tests/
├── docs/
├── .env.example
└── README.md
```

---

## How It Works

1. **Enter Project Requirements:** The user provides a description of the project received from a client.
2. **Analyze Requirements:** The NLP engine extracts and classifies important project information.
3. **Identify Missing Information:** The system detects unclear requirements, missing decisions, and contradictions.
4. **Generate Project Brief:** The extracted information is organized into a structured brief.
5. **Review Clarification Questions:** The user can identify important questions that should be answered by the client.
6. **Prepare Project Checklist:** The system generates an actionable checklist to support project planning.

---

## Installation and Setup

### Prerequisites

Make sure the following tools are installed:

- Python 3.10 or later
- Node.js and npm
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/DaggupatiChandraSekhar/BriefReady.git
cd BriefReady
```

### 2. Install Backend Dependencies

Create a virtual environment:

```bash
py -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

Install the required packages:

```bash
py -m pip install -r backend/requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the root directory.

For optional AI-assisted analysis, add:

```env
LLM_API_KEY=your_api_key
LLM_MODEL=your_supported_gemini_model
```

Replace the values with your actual configuration.

The rule-based NLP engine can operate without an AI API key.

**Important:** Never upload your `.env` file or API keys to GitHub.

### 4. Start the Backend

From the project root, execute:

```bash
py -m uvicorn backend.main:app --reload
```

The backend will run at:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

### 5. Install and Start the Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at:

`http://localhost:5173`

---

## API Endpoints

### Health Check

```http
GET /api/v1/health
```

Used to check backend availability.

### Project Requirement Analysis

```http
POST /api/v1/analyses
```

Example request:

```json
{
  "text": "I need a website for my bakery where customers can view cakes, check prices, place orders online, pay using UPI, and track their orders. The website should work on mobile phones and desktops. I need it completed within 30 days.",
  "assisted": false
}
```

Set `assisted` to `true` to enable optional AI-assisted analysis.

The response contains structured project analysis, including requirement findings, project brief, checklist, clarification questions, and analysis information.

**Maximum input length:** 10,000 characters.

---

## Testing

BriefReady includes automated tests to verify the NLP engine and backend functionality.

### Run NLP Engine Tests

```bash
py -m unittest discover -s tests -v
```

### Run Backend Tests

```bash
py -m pytest backend/tests -v
```

### Build the Frontend

```bash
cd frontend
npm run build
```

---

## Test Results

The following checks have successfully passed in the local development environment:

| Component | Result |
|---|---|
| NLP Engine | 29 tests passed |
| Backend API | 17 tests passed |
| Frontend Production Build | Successful |
| Total Backend and NLP Tests | 46 passed |

---

## Deployment

BriefReady contains two main application components:

**Frontend:** React application that can be built for production using Vite.

**Backend:** FastAPI application that provides the requirement analysis API.

The frontend production files are generated in:

```text
frontend/dist/
```

Production deployment requires configuring the frontend API connection, backend hosting, environment variables, and HTTPS.

---

## Team

BriefReady is developed as a collaborative hackathon project.

The project brings together frontend development, backend engineering, and AI/NLP technologies to improve the way project requirements are understood and planned.

---

## License

No license has been specified yet.

---

### BriefReady

**Understand requirements. Identify missing details. Build with clarity.**
