# PadCare GPT

An AI assistant built using Python and Streamlit to answer questions about PadCare Labs using publicly available information.

## How it Works
1. Public PadCare information is curated into a text knowledge base.
2. User inputs a question via a Streamlit UI.
3. An open-source LLM generates responses using only the provided data.
4. Prompt constraints reduce hallucinations.

## Tech Stack
- Python
- Streamlit
- HuggingFace Transformers (FLAN-T5)

## Data Sources
- PadCare official website
- Public articles and LinkedIn content

## Limitations
- Limited to static knowledge
- No live updates
- Basic UI

## Future Improvements
- Add document embedding
- Better UI
- Feedback-based accuracy validation
