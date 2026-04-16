import time
from agents import (
    build_reader_agent,
    build_search_agent,
    writer_chain,
    critic_chain
)


def run_research_pipeline(topic: str) -> dict:
    state = {}

    # ==============================
    # Step 1: Search Agent
    # ==============================
    print("\n" + "=" * 50)
    print("Step 1 - Search agent is working ...")
    print("=" * 50)

    try:
        search_agent = build_search_agent()

        search_result = search_agent.invoke({
            "messages": [
                ("user", f"Search for '{topic}'. Use a short query of 3-5 words only. Do not expand the query.")
            ]
        })

        state["search_results"] = search_result["messages"][-1].content

        print("\nSearch Result:\n", state["search_results"])

    except Exception as e:
        print("\n❌ Error in Search Agent:", str(e))
        state["search_results"] = "Search failed due to error."
        # continue pipeline instead of stopping


    # ==============================
    # Step 2: Reader / Scraper Agent
    # ==============================
    print("\n" + "=" * 50)
    time.sleep(5)  # ✅ wait to avoid rate limit
    print("Step 2 - Reader agent is scraping top resources ...")
    print("=" * 50)

    try:
        reader_agent = build_reader_agent()

        reader_result = reader_agent.invoke({
            "messages": [
                ("user",
                f"""Based on the following search results about '{topic}',

Pick the most relevant URL and scrape it for deeper, high-quality content.

Instructions:
- Choose the most useful and reliable link
- Use the scraping tool to extract detailed information
- Focus on meaningful content (ignore ads, navigation, etc.)

Search Results:
{state['search_results'][:800]}
""")
            ]
        })

        state["research"] = reader_result["messages"][-1].content

        print("\nResearch Data:\n", state["research"])

    except Exception as e:
        print("\n❌ Error in Reader Agent:", str(e))
        state["research"] = "Scraping failed due to error."


    # ==============================
    # Step 3: Writer Chain
    # ==============================
    print("\n" + "=" * 50)
    time.sleep(5)  # ✅ wait to avoid rate limit
    print("Step 3 - Writer is drafting the report ...")
    print("=" * 50)

    try:
        research_combined = (
            f"SEARCH RESULTS:\n{state['search_results']}\n\n"
            f"DETAILED SCRAPED CONTENT:\n{state['research']}"
        )

        report = writer_chain.invoke({
            "topic": topic,
            "research": research_combined
        })

        state["report"] = report

        print("\nGenerated Report:\n", state["report"])

    except Exception as e:
        print("\n❌ Error in Writer Chain:", str(e))
        state["report"] = "Report generation failed."


    # ==============================
    # Step 4: Critic Chain
    # ==============================
    print("\n" + "=" * 50)
    time.sleep(5)  # ✅ wait to avoid rate limit
    print("Step 4 - Critic is reviewing the report ...")
    print("=" * 50)

    try:
        feedback = critic_chain.invoke({
            "report": state["report"]
        })

        state["feedback"] = feedback

        print("\nCritic Report:\n", state["feedback"])

    except Exception as e:
        print("\n❌ Error in Critic Chain:", str(e))
        state["feedback"] = "Critic failed."


    return state


if __name__ == "__main__":
    topic = input("Enter the topic you want to research: ")
    run_research_pipeline(topic)