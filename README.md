# \# BriefReady

# 

# \*\*AI-Powered Project Brief Review \& Requirement Clarification\*\*

# 

# BriefReady helps freelancers and small teams turn unstructured client requests into clear, structured, actionable project briefs.

# 

# Instead of starting development with incomplete requirements, users can analyze a project request, identify missing decisions, review uncertainties, and prepare a practical project checklist.

# 

# \## Features

# 

# \- \*\*Requirement extraction:\*\* Identifies project objectives, deliverables, features, constraints, and deadlines.

# \- \*\*Requirement classification:\*\* Organizes findings into Confirmed, Unclear, and Missing categories.

# \- \*\*AI-assisted analysis:\*\* Provides optional AI-generated suggestions alongside the rule-based NLP engine.

# \- \*\*Project brief generation:\*\* Converts client requests into structured project information.

# \- \*\*Clarification questions:\*\* Highlights important unanswered questions that should be discussed with clients.

# \- \*\*Actionable checklist:\*\* Organizes project tasks into useful categories.

# \- \*\*Evidence-based findings:\*\* Connects confirmed requirements to the original client request.

# \- \*\*Input validation:\*\* Handles empty requests, invalid inputs, and oversized requests.

# \- \*\*API protection:\*\* Includes request rate limiting and standardized error responses.

# 

# \## Technology Stack

# 

# | Component | Technology |

# |---|---|

# | Frontend | React, TypeScript, Vite |

# | Backend | Python, FastAPI |

# | NLP Engine | Python, Rule-based NLP |

# | AI Assistance | Google Gemini API |

# | API Validation | Pydantic |

# | Testing | unittest, pytest, Vitest |

# 

# \## Project Structure

# 

# ```text

# BriefReady/

# │

# ├── backend/

# │   ├── api/

# │   ├── schemas/

# │   ├── services/

# │   ├── tests/

# │   ├── config.py

# │   ├── main.py

# │   └── requirements.txt

# │

# ├── engine/

# │   ├── extractor.py

# │   ├── classifier.py

# │   ├── rules.py

# │   ├── decision\_catalog.py

# │   ├── ambiguity.py

# │   ├── contradiction.py

# │   ├── validator.py

# │   ├── generator.py

# │   └── llm\_client.py

# │

# ├── frontend/

# │   ├── src/

# │   ├── public/

# │   ├── package.json

# │   └── vite.config.ts

# │

# ├── tests/

# │

# ├── docs/

# ├── .env.example

# └── README.md

# ```

# 

# \## Installation and Setup

# 

# \### Prerequisites

# 

# \- Python 3.10 or later

# \- Node.js and npm

# \- Git

# 

# \### 1. Clone the repository

# 

# ```bash

# git clone https://github.com/DaggupatiChandraSekhar/BriefReady.git

# cd BriefReady

# ```

# 

# \### 2. Set up the Python environment

# 

# ```bash

# py -m venv .venv

# ```

# 

# Activate the environment on Windows:

# 

# ```powershell

# .venv\\Scripts\\activate

# ```

# 

# Install backend dependencies:

# 

# ```bash

# py -m pip install -r backend/requirements.txt

# ```

# 

# Install any additional root-level dependencies listed in `requirements.txt`, if present.

# 

# \### 3. Configure environment variables

# 

# Create a `.env` file in the project root.

# 

# For optional AI-assisted analysis, configure:

# 

# ```env

# LLM\_API\_KEY=your\_api\_key

# LLM\_MODEL=your\_supported\_gemini\_model

# ```

# 

# Keep API keys private. Never commit `.env` to GitHub.

# 

# The rule-based engine can be used without optional AI assistance.

# 

# \### 4. Start the backend

# 

# From the project root:

# 

# ```bash

# py -m uvicorn backend.main:app --reload

# ```

# 

# Backend:

# 

# http://127.0.0.1:8000

# 

# API documentation:

# 

# http://127.0.0.1:8000/docs

# 

# \### 5. Start the frontend

# 

# Open another terminal:

# 

# ```bash

# cd frontend

# npm install

# npm run dev

# ```

# 

# Frontend:

# 

# http://localhost:5173

# 

# The Vite development server proxies `/api` requests to the local backend on port 8000.

# 

# \## API Reference

# 

# \### Health Check

# 

# ```http

# GET /api/v1/health

# ```

# 

# \### Analyze Project Request

# 

# ```http

# POST /api/v1/analyses

# Content-Type: application/json

# ```

# 

# Example request:

# 

# ```json

# {

# &#x20; "text": "I need a website for my bakery where customers can view cakes, check prices, place orders online, pay using UPI, and track their orders. The website should work on mobile phones and desktops. I need it completed within 30 days.",

# &#x20; "assisted": false

# }

# ```

# 

# Set `assisted` to `true` to enable optional AI-assisted suggestions.

# 

# The API returns structured analysis containing:

# 

# \- Analysis ID

# \- Project type

# \- Requirement findings

# \- Generated project brief

# \- Project checklist

# \- Clarification questions

# \- Optional analysis notice

# 

# \*\*Input limit:\*\* 10,000 characters.

# 

# \*\*Rate limit:\*\* 30 analysis requests per minute per client IP.

# 

# \## Running Tests

# 

# \### NLP Engine Tests

# 

# From the project root:

# 

# ```bash

# py -m unittest discover -s tests -v

# ```

# 

# \### Backend Tests

# 

# ```bash

# py -m pytest backend/tests -v

# ```

# 

# \### Frontend Production Build

# 

# ```bash

# cd frontend

# npm run build

# ```

# 

# \### Frontend Tests

# 

# ```bash

# cd frontend

# npm test

# ```

# 

# \## Current Verification

# 

# The following checks have passed in the development environment:

# 

# | Test | Result |

# |---|---:|

# | NLP engine tests | 29 passed |

# | Backend API tests | 17 passed |

# | Frontend TypeScript and Vite build | Successful |

# | Total backend and NLP tests | 46 passed |

# 

# These results represent local development verification, not independent production testing.

# 

# \## Deployment Notes

# 

# BriefReady consists of two deployable components:

# 

# 1\. \*\*Frontend:\*\* Build the React application using `npm run build`. The production output is generated in `frontend/dist`.

# 2\. \*\*Backend:\*\* Deploy the FastAPI application using an ASGI server such as Uvicorn.

# 

# For production deployment:

# 

# \- Configure the frontend to communicate with the deployed backend API.

# \- Configure a reverse proxy or equivalent API routing for `/api`.

# \- Set environment variables securely on the hosting platform.

# \- Configure CORS if frontend and backend use different origins.

# \- Use HTTPS.

# \- Never expose API keys in frontend code.

# \- Verify the health endpoint and perform an actual analysis request after deployment.

# 

# Docker deployment configuration is not included in this setup.

# 

# \## Team

# 

# \*\*BriefReady\*\* is a collaborative project developed as a hackathon solution.

# 

# The team combines frontend development, backend API development, and AI/NLP engineering to simplify project requirement analysis.

# 

# \## License

# 

# Add the appropriate project license before distributing this software publicly.

# 

# \---

# 

# \*\*BriefReady — Turn unclear client requests into clear project plans.\*\*

