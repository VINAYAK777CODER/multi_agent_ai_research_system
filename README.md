# 🚀 Multi-Agent AI Research System

> **Automate the complete research workflow** — from web search to structured report generation and AI-powered evaluation.

---

## 🧠 Overview

This project is a **Multi-Agent AI Research System** that replaces a single monolithic LLM with multiple **specialized agents**, each responsible for a distinct task in the research pipeline. This modular design improves accuracy, reliability, and scalability.

Given any topic, the system autonomously:

| Step | Agent / Chain | Action |
|------|--------------|--------|
| 1️⃣ | **Search Agent** | Searches the web for relevant information |
| 2️⃣ | **Reader Agent** | Extracts and cleans content from the best source |
| 3️⃣ | **Writer Chain** | Generates a structured research report |
| 4️⃣ | **Critic Chain** | Critically evaluates and scores the report |

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        USER INPUT                           │
│                    (Research Topic)                         │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                    🔎 SEARCH AGENT                          │
│                                                             │
│  • Converts topic → concise query (3–5 words)               │
│  • Tool: search_web (Tavily API)                            │
│  • Output: title, URL, snippet (structured results)         │
└─────────────────────────┬───────────────────────────────────┘
                          │
                 [Search Results]
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                    📖 READER AGENT                          │
│                                                             │
│  • Selects the most relevant URL                            │
│  • Tool: scrape_url (BeautifulSoup)                         │
│  • Cleans: scripts, navigation, boilerplate                 │
│  • Output: readable extracted text                          │
└──────────────┬──────────────────────────┬───────────────────┘
               │                          │
     [Search Results]            [Scraped Content]
               │                          │
               └────────────┬─────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    ✍️ WRITER CHAIN                          │
│                                                             │
│  Input:  Search Results + Scraped Content                   │
│  Output: Structured Research Report                         │
│                                                             │
│  Report Sections:                                           │
│    ├── 📌 Introduction                                      │
│    ├── 🔍 Key Findings                                      │
│    ├── 📝 Conclusion                                        │
│    └── 🔗 Sources                                           │
└─────────────────────────┬───────────────────────────────────┘
                          │
                   [Draft Report]
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                    🧠 CRITIC CHAIN                          │
│                                                             │
│  • Evaluates report quality                                 │
│  • Output:                                                  │
│      ├── ⭐ Score (out of 10)                               │
│      ├── ✅ Strengths                                       │
│      ├── 🔧 Areas to Improve                               │
│      └── 📋 Final Verdict                                   │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                     FINAL OUTPUT                            │
│            Report + Evaluation Score                        │
└─────────────────────────────────────────────────────────────┘
```

### Pipeline Flow (Simplified)

```
User Input → Search Agent → Reader Agent → Writer Chain → Critic Chain → Final Output
```

---

## 🤖 Agents & Their Roles

### 🔎 Search Agent

- **Goal:** Find relevant and recent information on the web
- **Tool:** `search_web` (Tavily API)
- Converts the input topic into a concise 3–5 word query
- Fetches and returns top results as structured data: title, URL, snippet

---

### 📖 Reader Agent

- **Goal:** Extract detailed content from the best web page
- **Tool:** `scrape_url` (BeautifulSoup)
- Selects the most relevant URL from search results
- Scrapes and cleans the page — removes scripts, navigation, and other noise
- Returns clean, readable research data

---

## 🔗 Chains (Non-Agent Components)

### ✍️ Writer Chain

- **Goal:** Generate a structured, factual research report
- **Input:** Search results + scraped content
- **Output:** Report with Introduction, Key Findings, Conclusion, and Sources
- Uses structured prompt templates for clarity and consistency

### 🧠 Critic Chain

- **Goal:** Evaluate the quality of the generated report
- **Output:** Score (out of 10), Strengths, Areas to Improve, Final Verdict
- Acts as a self-evaluation feedback loop to improve content reliability

---

## ⚙️ How It Works (Step-by-Step)

**1️⃣ Search Phase**
The topic is passed to the Search Agent, which fetches the top relevant web results via the Tavily API.

**2️⃣ Extraction Phase**
The Reader Agent picks the best result URL, scrapes the page with BeautifulSoup, and produces clean research text.

**3️⃣ Generation Phase**
The Writer Chain combines the search results and scraped content, then generates a structured multi-section report.

**4️⃣ Evaluation Phase**
The Critic Chain reviews the report and outputs a quality score with actionable feedback.

---

## 🧠 Key Concepts Used

- **Multi-Agent Systems** — Different agents handle different responsibilities
- **ReAct Pattern** — Agents decide when and how to use tools
- **Tool Calling** — External APIs integrated into the reasoning loop
- **Prompt Engineering** — Structured outputs via carefully designed templates
- **Sequential Pipeline** — Clean step-by-step execution with separation of concerns

---

## ⚡ Design Highlights

- ✅ Modular architecture — each component is fully independent
- ✅ Robust error handling — pipeline continues even if one step fails
- ✅ Clean separation of concerns across agents and chains
- ✅ Real-world data integration via live web search + scraping
- ✅ Self-evaluation loop using an AI critic

---

## 🚧 Current Limitations

- No long-term memory between sessions
- No vector database (RAG not yet implemented)
- Single-source scraping (no multi-source aggregation)
- Limited research depth per query

---

## 🚀 Future Improvements

- Add **vector database for RAG** (Retrieval-Augmented Generation)
- Enable **multi-source aggregation** for richer reports
- Introduce **persistent memory** for iterative research sessions
- Improve source ranking and selection logic
- Support **parallel agent execution** for faster pipelines

---

## 💡 Why This Project Matters

This system demonstrates:

- Practical implementation of **Agentic AI**
- Real-world use of **LLMs with external tools**
- Deep understanding of **AI workflow design**
- Ability to build **end-to-end intelligent systems**

---

## 🏁 Summary

This project mimics the way a human researcher works:

```
Search → Read → Understand → Write → Review
```

By breaking the process into **specialized intelligent agents**, the system becomes more scalable, reliable, and explainable than any single-model approach.