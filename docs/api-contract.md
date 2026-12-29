# BriefReady API Contract

**Version:** 1.0  
**Project:** BriefReady  
**Purpose:** Define the shared communication format between the Frontend, Backend API, and AI/NLP Engine.

## 1. System Communication Flow

1. Frontend collects the client's project request.
2. Frontend sends the request to the Backend API.
3. Backend validates the request and calls the AI/NLP Engine.
4. Engine analyzes the text and generates structured findings.
5. Backend returns the analysis as JSON.
6. Frontend displays the findings, project brief, checklist, and clarification questions.

## 2. API Base URL

Local development:

`http://localhost:8000`

## 3. Health Check

**Endpoint:** `GET /api/v1/health`

Expected response:

```json
{
  "status": "healthy",
  "service": "BriefReady API",
  "version": "1.0.0"
}
```

## 4. Analyze Project Request

**Endpoint:** `POST /api/v1/analyses`

**Content-Type:** `application/json`

### Request Format

```json
{
  "text": "I need a modern website for my bakery. It should have a homepage, menu and contact page. Customers should be able to order cakes online. I need it quickly.",
  "assisted": true
}
```

### Request Fields

| Field | Type | Required | Description |
|---|---|---|---|
| text | string | Yes | Original client project request |
| assisted | boolean | No | Enables optional AI-assisted analysis |

### Validation Rules

- Empty text returns HTTP 400.
- Text longer than 10,000 characters returns HTTP 413.
- Invalid request body returns HTTP 422.
- Rate limit exceeded returns HTTP 429.
- Unexpected server failure returns HTTP 500.
- Original text must never be silently truncated.

## 5. Analysis Response Format

```json
{
  "analysisId": "analysis-001",
  "mode": "rules_only",
  "projectType": "website",
  "findings": [
    {
      "id": "finding-001",
      "status": "confirmed",
      "category": "page",
      "label": "Homepage",
      "evidence": {
        "quote": "homepage",
        "start": 35,
        "end": 43
      },
      "reason": "The client explicitly requested a homepage.",
      "origin": "rule"
    },
    {
      "id": "finding-002",
      "status": "unclear",
      "category": "quality",
      "label": "Fast delivery",
      "evidence": {
        "quote": "quickly",
        "start": 114,
        "end": 121
      },
      "reason": "The client mentioned speed without specifying a deadline.",
      "origin": "rule"
    },
    {
      "id": "finding-003",
      "status": "missing",
      "category": "deadline",
      "label": "Project deadline",
      "evidence": null,
      "reason": "No specific deadline was provided.",
      "origin": "system"
    }
  ],
  "brief": {
    "projectOverview": "A website for a bakery.",
    "objectives": [],
    "deliverables": [
      "Homepage",
      "Menu page",
      "Contact page",
      "Online cake ordering"
    ],
    "constraints": [],
    "deadline": null,
    "responsibilities": [],
    "acceptanceCriteria": []
  },
  "checklist": [
    {
      "id": "task-001",
      "group": "Pages",
      "text": "Create homepage",
      "sourceFindingIds": ["finding-001"],
      "checked": false
    }
  ],
  "questions": [
    {
      "id": "question-001",
      "text": "When do you need the website completed?",
      "priority": "high",
      "findingIds": ["finding-003"]
    }
  ],
  "notice": null
}
```

This is an illustrative response structure. Actual findings and evidence must be derived from the input text and validated by the engine.

## 6. Finding Statuses

### Confirmed
A requirement explicitly stated or clearly affirmed by the client.

### Unclear
A requirement that is vague, incomplete, hedged, or conflicting.

### Missing
An important decision that the client has not specified.

Missing findings must have:

`evidence: null`

They must not contain invented source quotations.

## 7. Evidence Rules

- Evidence quotes must come from the original request.
- Quotes must match the source text exactly.
- Start and end offsets use zero-based indexing.
- End offset is exclusive.
- Unsupported facts must never become confirmed requirements.
- Model-generated suggestions must be validated before inclusion.

## 8. Brief Structure

The generated brief contains:

- Project overview
- Objectives
- Deliverables
- Constraints
- Deadline
- Responsibilities
- Acceptance criteria

Unspecified information must remain empty or null and be displayed as:

`To be confirmed`

Assumptions must never be silently presented as confirmed requirements.

## 9. Checklist Structure

Checklist groups:

- Pages
- Features
- Content
- Assets
- Delivery
- Decisions

Each item contains:

- Unique ID
- Group
- Text
- Source finding IDs
- Completion state

Checking an item must not change the finding's classification.

## 10. Clarification Questions

Each question contains:

- Unique ID
- Question text
- Priority
- Related finding IDs

Priority values:

- high
- medium
- low

The interface displays the top 7 questions and keeps remaining questions available.

## 11. Error Response

```json
{
  "error": {
    "code": "EMPTY_REQUEST",
    "message": "Please enter a project request before analyzing."
  }
}
```

Supported error codes:

- EMPTY_REQUEST
- REQUEST_TOO_LONG
- INVALID_BODY
- ANALYSIS_FAILED

## 12. Module Responsibilities

### Frontend
- Send project request to API.
- Display analysis results.
- Support editing and corrections.
- Manage checklist interactions.
- Display and copy generated outputs.

### Backend
- Validate incoming request.
- Call the analysis engine.
- Validate response structure.
- Return JSON response.
- Handle errors safely.

### AI/NLP Engine
- Segment original text.
- Extract candidate requirements.
- Classify findings.
- Validate source evidence.
- Detect ambiguity and contradictions.
- Detect missing decisions.
- Generate brief, checklist, and questions.

## 13. Core Product Rule

BriefReady must distinguish confirmed requirements, unclear wording, and missing decisions.

It must never present an assumption as a confirmed client requirement.

All generated outputs are drafts for human review.
