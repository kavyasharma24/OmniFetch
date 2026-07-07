"""
Streamlit UI for the Multi-Agent Research System.

Drop this file into your MultiAgentSystem/ folder (same level as
pipeline.py, agents.py, tools.py) and run:

    streamlit run streamlit_app.py

It re-uses your existing agents/chains from agents.py and mirrors the
same 4-step flow as pipeline.run_research_pipeline, but shows live
progress for each step instead of only printing to the terminal.
"""

import streamlit as st

from agents import (
    build_reader_agent,
    build_search_agent,
    writer_chain,
    critic_chain,
)

st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="🔎",
    layout="wide",
)

# ---------------------------------------------------------
# Session state
# ---------------------------------------------------------
if "result" not in st.session_state:
    st.session_state.result = None
if "topic" not in st.session_state:
    st.session_state.topic = ""


def extract_tool_output(messages):
    """Grab the first ToolMessage content, fall back to last message."""
    for msg in messages:
        if msg.__class__.__name__ == "ToolMessage":
            return msg.content
    return messages[-1].content


def run_pipeline_with_ui(topic: str) -> dict:
    """Same 4 steps as pipeline.run_research_pipeline, with live UI feedback."""
    state = {}

    # Step 1 - Search Agent
    with st.status("🔍 Step 1 — Search Agent is looking things up...", expanded=True) as status:
        search_agent = build_search_agent()
        search_result = search_agent.invoke(
            {
                "messages": [
                    (
                        "user",
                        f"Find recent, reliable and detailed information about: {topic}",
                    )
                ]
            }
        )
        state["search_results"] = extract_tool_output(search_result["messages"])
        st.write(state["search_results"])
        status.update(label="✅ Step 1 — Search complete", state="complete", expanded=False)

    # Step 2 - Reader Agent
    with st.status("📖 Step 2 — Reader Agent is scraping the top source...", expanded=True) as status:
        reader_agent = build_reader_agent()
        reader_result = reader_agent.invoke(
            {
                "messages": [
                    (
                        "user",
                        f"""Based on the following search results about '{topic}'.

Pick the SINGLE most relevant URL.

You MUST use the scrape_url tool.

Do NOT answer from your own knowledge.

Use the tool to scrape the selected URL.

Return only the scraped content.

Search Results:

{state["search_results"]}
""",
                    )
                ]
            }
        )
        state["scraped_content"] = reader_result["messages"][-1].content
        st.write(state["scraped_content"])
        status.update(label="✅ Step 2 — Scraping complete", state="complete", expanded=False)

    # Step 3 - Writer
    with st.status("✍️ Step 3 — Writer is drafting the report...", expanded=True) as status:
        research_combined = (
            f"SEARCH RESULTS:\n{state['search_results']}\n\n"
            f"SCRAPED CONTENT:\n{state['scraped_content']}"
        )
        state["report"] = writer_chain.invoke(
            {"topic": topic, "research": research_combined}
        )
        st.markdown(state["report"])
        status.update(label="✅ Step 3 — Report drafted", state="complete", expanded=False)

    # Step 4 - Critic
    with st.status("🧐 Step 4 — Critic is reviewing the report...", expanded=True) as status:
        state["feedback"] = critic_chain.invoke({"report": state["report"]})
        st.write(state["feedback"])
        status.update(label="✅ Step 4 — Review complete", state="complete", expanded=False)

    return state


# ---------------------------------------------------------
# Sidebar
# ---------------------------------------------------------
with st.sidebar:
    st.title("🔎 Research Assistant")
    st.caption("Multi-agent pipeline: Search → Read → Write → Critique")
    topic_input = st.text_input("Research topic", placeholder="e.g. Latest advances in solid-state batteries")
    run_clicked = st.button("Run pipeline", type="primary", use_container_width=True)
    st.divider()
    st.caption("Uses your existing `agents.py` (search agent, reader agent, writer chain, critic chain).")

st.title("Multi-Agent Research System")

if run_clicked:
    if not topic_input.strip():
        st.warning("Please enter a topic before running the pipeline.")
    else:
        st.session_state.topic = topic_input.strip()
        with st.spinner("Running full pipeline — this can take a minute..."):
            try:
                st.session_state.result = run_pipeline_with_ui(st.session_state.topic)
            except Exception as e:
                st.session_state.result = None
                st.error(f"Pipeline failed: {e}")

# ---------------------------------------------------------
# Results
# ---------------------------------------------------------
if st.session_state.result:
    state = st.session_state.result
    st.success(f"Done! Research topic: **{st.session_state.topic}**")

    tab_report, tab_critic, tab_search, tab_scraped = st.tabs(
        ["📄 Final Report", "🧐 Critic Feedback", "🔍 Search Results", "📖 Scraped Content"]
    )

    with tab_report:
        st.markdown(state["report"])
        st.download_button(
            "Download report as Markdown",
            data=state["report"],
            file_name="report.md",
            mime="text/markdown",
        )

    with tab_critic:
        st.write(state["feedback"])

    with tab_search:
        st.write(state["search_results"])

    with tab_scraped:
        st.write(state["scraped_content"])
else:
    st.info("Enter a topic in the sidebar and click **Run pipeline** to get started.")