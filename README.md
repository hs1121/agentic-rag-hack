# 🤖 Agentic RAG Challenge – Cypher 2025

Dynamic Knowledge Assistant with Multi-Agent Collaboration.  
This project implements a **multi-agent Retrieval-Augmented Generation (RAG) pipeline** that dynamically adapts to different query types and integrates:

- **Local knowledge sources** (structured/unstructured data).  
- **Live web data** (real-time search).  
- **External APIs** (optional extensions, e.g., weather).  

The assistant behaves like a **knowledge companion**, not just a static Q&A bot.

---

## 🚀 Features

- **Multi-Agent Architecture**  
  - **Retriever Agents**: Local KB, Web search, External APIs.  
  - **Reasoner Agent**: Synthesizes and reasons across sources.  
  - **Summarizer Agent**: Produces user-friendly, clear responses.  
  - **Verifier Agent**: Ensures reliability, adds citations.  
  - **Controller**: Orchestrates the pipeline.

- **Dynamic Query Handling**  
  - **Factual queries** → concise, cited answers.  
  - **Open-ended queries** → synthesized multi-source insights.  
  - **Reasoning-heavy queries** → step-by-step reasoning chain.  

- **Transparency & Trust**  
  - Inline citations from local/web/API sources.  
  - Traceable reasoning steps.  
  - Minimal hallucination with verification layer.

---

## 🗂️ Project Structure

