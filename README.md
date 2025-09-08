# LLM Spec Q&A Challenge

## Goal
Build a full-stack web app that answers questions about a system specification (backend/spec.pdf & spec.json) using an LLM.  

## Running Locally / Codespaces
1. Open this repo in **GitHub Codespaces** (or local devcontainer).  
2. pip install -r backend/requirements.txt
3. Start backend:
    uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
4. Open `frontend/index.html` in browser preview.  
5. Ask a question and see the placeholder answer.  

## Tasks for Candidates
- Build frontend chat interface
- Replace placeholder with real LLM API call.  
- Maintain conversation context.  
- Bonus: Reference the material used to answer the question
- Bonus: 

## Sample questions
- What is the maximum number of I²S/TDM channels supported by the CS42L42?
- What packages is the CS42L42 available in?
- What is the operating supply voltage range?
- What is the typical power consumption in playback mode?
- How does the power consumption differ between low-power playback and full-performance playback?
- What external components are recommended for the MIC input?
- If I want to minimize power consumption in headset playback, which registers or modes should I configure?
- Does the CS42L42 support differential headphone output?
