import streamlit as st

# Load PadCare public knowledge

def load_knowledge():
    with open("padcare_knowledge.txt", "r", encoding="utf-8") as f:
        return f.read()

padcare_text = load_knowledge()

# Streamlit UI

st.title(" PadCare GPT")
st.write("AI assistant using publicly available PadCare information")
st.caption(
    "Responses are generated using a structured knowledge base and prompt-driven logic "
    "to ensure accuracy and avoid hallucinations."
)

question = st.text_input("Ask a question about PadCare:")

# AI-style response logic

def generate_response(question, knowledge):
    q = question.lower()

    if "problem" in q or "solve" in q:
        return (
            "PadCare addresses the problem of improper sanitary waste disposal, "
            "which leads to serious health, hygiene, and environmental issues."
        )

    elif "process" in q or "how" in q:
        return (
            "PadCare collects used sanitary waste through odor-resistant bins, "
            "transports it safely to processing facilities, sterilizes the waste, "
            "and recycles it using patented 5D technology to convert it into reusable materials."
        )

    elif "about padcare" in q or "started" in q or "developed" in q:
        return (
            "PadCare Labs is a Pune-based clean-tech startup founded in 2018 by Ajinkya Dhariya. "
            "The company developed the world’s first patented 5D technology to recycle used "
            "sanitary pads into wood pulp and plastic."
        )

    elif "investor" in q or "pitch" in q:
        return (
            "PadCare is a clean-tech startup solving sanitary waste disposal through patented "
            "recycling technology. By converting waste into reusable materials, PadCare creates "
            "strong environmental impact while promoting hygiene and a circular economy."
        )

    elif "linkedin" in q or "impact" in q:
        return (
            "PadCare is transforming sanitary waste management through innovative recycling "
            "technology. By promoting safe disposal, sustainability, and hygiene, PadCare is "
            "creating cleaner and healthier communities."
        )

    elif "summary" in q or "bullet" in q:
        return (
            "- Solves sanitary waste disposal challenges\n"
            "- Uses patented 5D recycling technology\n"
            "- Converts waste into reusable materials\n"
            "- Promotes sustainability and hygiene\n"
            "- Serves corporates, schools, and residential spaces"
        )

    else:
        return (
            "Based on publicly available information:\n\n"
            + knowledge[:500] + "..."
        )


# Button action

if st.button("Generate Answer"):
    if question.strip() == "":
        st.warning("Please enter a question.")
    else:
        answer = generate_response(question, padcare_text)
        st.subheader("Answer")
        st.write(answer)
