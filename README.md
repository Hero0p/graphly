
# Graphly

Graphly is an AI-powered knowledge graph extraction and visualization platform. It processes raw text or URLs to generate structured graph data (nodes and edges) using Google Gemini, and visualizes the relationships in an interactive graph interface.

## Features

- **Knowledge Extraction**: Extracts entities and relationships from any URL or text input using Google Gemini AI.
- **Interactive Visualization**: Explore the generated knowledge graph with Cytoscape.js.
- **Customizable Layouts**: Switch between different graph layouts (Cola, Dagre, Grid, Circle, etc.) to better understand the structure.
- **Graph Editing**: (Planned/In Progress) Ability to refine the graph by adding or removing nodes and edges.
- **Dark Mode UI**: A sleek, modern dark-themed interface built with Tailwind CSS.

## Tech Stack

### Frontend
- **Framework**: React 19 + Vite
- **Language**: TypeScript
- **Styling**: Tailwind CSS v4
- **Visualization**: Cytoscape.js, React Cytoscape.js
- **Icons**: Lucide React
- **HTTP Client**: Axios

### Backend
- **Framework**: FastAPI
- **Language**: Python 3.11+
- **AI/LLM**: Google Gemini (via `google-generativeai` & `langchain`)
- **Graph Processing**: NetworkX
- **Text Processing**: Spacy, Tiktoken, RapidFuzz
- **Web Scraping**: Trafilatura

## Prerequisites

- **Node.js**: v18 or higher
- **Python**: v3.11 or higher
- **Google Gemini API Key**: Get one from [Google AI Studio](https://aistudio.google.com/)

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd Graphly
   ```

2. **Backend Setup:**
    Navigate to the backend directory:
   ```bash
   cd backend
   ```

   Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

   Install dependencies:
   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```

   Set up environment variables:
   Create a `.env` file in the `backend` directory and add your API key:
   ```env
   GEMINI_API_KEY=your_actual_api_key_here
   ```

   Start the backend server:
   ```bash
   uvicorn app.main:app --reload
   ```
   The backend will be available at `http://localhost:8000`.

3. **Frontend Setup:**
   Open a new terminal and navigate to the frontend directory:
   ```bash
   cd graphly-frontend
   ```

   Install dependencies:
   ```bash
   npm install
   ```

   Start the development server:
   ```bash
   npm run dev
   ```
   The frontend will be available at `http://localhost:5173`.

## Usage

1. Open your browser and go to `http://localhost:5173`.
2. Enter a URL or paste text into the input field.
3. Click "Generate Graph".
4. Explore the visualized knowledge graph!
