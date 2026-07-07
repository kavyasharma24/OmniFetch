from agents import (
    build_reader_agent,
    build_search_agent,
    writer_chain,
    critic_chain,
)


def run_research_pipeline(topic: str) -> dict:

    state = {}

    # ===========================
    # Step 1 - Search Agent
    # ===========================

    print("\n" + "=" * 50)
    print("Step 1 - Search Agent is working...")
    print("=" * 50)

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

    print("\n========== DEBUG ==========")

    for i, msg in enumerate(search_result["messages"]):
        print(f"\n----- Message {i} -----")
        print("Class :", msg.__class__.__name__)
        print("Content :", msg.content)

    print("\n===========================\n")

    tool_output = None

    for msg in search_result["messages"]:
        if msg.__class__.__name__ == "ToolMessage":
            tool_output = msg.content
            break

    if tool_output:
        state["search_results"] = tool_output
    else:
        state["search_results"] = search_result["messages"][-1].content

    print(state["search_results"])

    # ===========================
    # Step 2 - Reader Agent
    # ===========================

    print("\n" + "=" * 50)
    print("Step 2 - Reader Agent is scraping top resources...")
    print("=" * 50)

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

    print("\nScraped Content:\n")
    print(state["scraped_content"])

    # ===========================
    # Step 3 - Writer
    # ===========================

    print("\n" + "=" * 50)
    print("Step 3 - Writer is drafting the report...")
    print("=" * 50)

    research_combined = (
        f"SEARCH RESULTS:\n{state['search_results'][:1800]}\n\n"
        f"SCRAPED CONTENT:\n{state['scraped_content'][:1600]}"
    )

    state["report"] = writer_chain.invoke(
        {
            "topic": topic,
            "research": research_combined,
        }
    )

    print("\nFinal Report\n")
    print(state["report"])

    # ===========================
    # Step 4 - Critic
    # ===========================

    print("\n" + "=" * 50)
    print("Step 4 - Critic is reviewing the report...")
    print("=" * 50)

    state["feedback"] = critic_chain.invoke(
        {
            "report": state["report"],
        }
    )

    print("\nCritic Report\n")
    print(state["feedback"])

    return state


if __name__ == "__main__":
    topic = input("\nEnter a research topic: ")
    run_research_pipeline(topic)