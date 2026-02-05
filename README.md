# PadCare GPT

PadCare GPT is a lightweight AI assistant built to answer questions about PadCare Labs using **only publicly available information**.  
The tool is designed as an internal assistant that can help leadership or team members quickly understand PadCare’s mission, process, and impact.

---

## Problem Statement

PadCare Labs works in the sustainability and sanitary waste management domain.  
Internal teams often need quick, accurate summaries, explanations, or content related to PadCare without searching through multiple sources.

The goal of this project is to build a simple AI-powered assistant that:
- Uses only public information
- Avoids hallucinations
- Is fast, transparent, and reliable

---

## Solution Overview

PadCare GPT uses a **structured knowledge base** combined with **prompt-driven logic** to generate accurate responses.  
Instead of relying on external or paid APIs, the assistant operates on curated public data to ensure clarity and correctness.

The application supports common queries such as:
- What problem does PadCare solve?
- How does PadCare’s recycling process work?
- Create a short investor pitch
- Write a LinkedIn post about PadCare’s impact
- Summarize PadCare’s work in bullet points

---

## How It Works

1. Publicly available information about PadCare is curated and stored in a text-based knowledge file.
2. The user enters a question through a simple Streamlit interface.
3. The system analyzes the question using keyword-based prompt logic.
4. A relevant, structured response is generated using the stored knowledge.
5. Outputs are controlled to avoid assumptions or hallucinated information.

---

## Tech Stack

- **Python**
- **Streamlit** (for UI)
- **Text-based Knowledge Store**
- Prompt-driven AI logic (no paid APIs)

---

## Data Sources

All information used in this project is gathered from **public sources**, including:
- PadCare official website
- Public articles and blogs
- Public LinkedIn posts and company descriptions

No private or paid data sources were used.

---

## Why This Approach

- Ensures accuracy and reliability
- Avoids hallucinations common in unrestricted AI models
- Easy to maintain and extend
- Suitable for sustainability-focused organizations where correctness is critical

---

## Limitations

- Knowledge is static and must be manually updated
- Does not use live data or real-time updates
- Limited to predefined question patterns

---

## Future Improvements

- Add document embeddings for semantic search
- Support dynamic data updates
- Improve UI/UX
- Add confidence scoring for responses
- Integrate lightweight open-source LLMs in a production-safe environment

---

## How to Run the Project

1. Install dependencies:
   bash
   pip install streamlit
