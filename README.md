# Python Fast-Track

A structured, hands-on Python learning journey focused on practical software engineering and AI engineering.

This repository documents my progress from Python fundamentals to building AI-powered applications, with exercises, code examples, notes, experiments, and practical projects.

The goal is not simply to learn Python syntax. It is to understand how Python works, write maintainable code, and apply it to real-world AI engineering problems.

---

## About This Learning Journey

I'm primarily focused on backend software engineering with **Java, Spring Boot, TypeScript, and Node.js**.

I'm learning Python to develop practical AI engineering skills, particularly in:

- Retrieval-Augmented Generation (RAG)
- Model Context Protocol (MCP)
- LLM integrations
- AI agents and agentic workflows
- Vector databases and semantic search
- Model customization and fine-tuning
- AI data preparation and evaluation

My professional direction combines backend engineering with modern AI application development. My team primarily uses **Express.js and TypeScript** for backend development, with **Amazon Bedrock** for managed foundation-model capabilities.

Python plays an important supporting role in this ecosystem, particularly for data processing, model experimentation, evaluation, and AI/ML tooling.

Since I already have backend development experience, this curriculum prioritizes Python-specific concepts and practical AI engineering skills rather than unnecessarily repeating general backend concepts.

## Learning Methodology

Each lesson follows a focused learning process:

1. Learn one concept at a time.
2. Understand the underlying mechanics when important.
3. Compare Python concepts with Java and TypeScript.
4. Explore practical AI engineering applications.
5. Complete exercises independently.
6. Review mistakes and improve implementations.
7. Write concise notes for future revision.

**Study target:** Approximately 20–30 minutes per focused session.

The priority is understanding, practical application, and long-term retention.

---

# Curriculum & Progress

## Phase 1 — Python Fundamentals

**Goal:** Build a strong understanding of Python syntax, language features, and core programming concepts.

<badge>Completed</badge>

| Lesson | Topic                                                 | Status    |
| ------ | ----------------------------------------------------- | --------- |
| 01     | Python Basics: Variables, Types, Conditions and Loops | Completed |
| 02     | Functions, Parameters, Return Values and Scope        | Completed |
| 03     | Collections: Lists, Tuples, Sets and Dictionaries     | Completed |
| 04     | Mutability, Immutability, References and Copying      | Completed |
| 05     | Unpacking and Enumerate                               | Completed |
| 06     | Exception Handling                                    | Completed |
| 07     | Modules, Packages and Imports                         | Completed |
| 08     | Classes, Objects, Constructors and `self`             | Completed |
| 09     | OOP: Inheritance, Composition and Polymorphism        | Completed |
| 10     | Special Methods, Dataclasses and Properties           | Completed |
| 11     | Type Hints and Modern Python Typing                   | Completed |
| 12     | Iterators, Generators and Decorators                  | Completed |

## Phase 2 — Practical Python Development

**Goal:** Understand Python's development ecosystem and acquire the practical skills needed for AI engineering.

<badge>Core lessons completed</badge>

| Lesson | Topic                                                  | Status           |
| ------ | ------------------------------------------------------ | ---------------- |
| 13     | Virtual Environments, pip and Dependency Management    | Completed        |
| 14     | Project Structure and Configuration Management         | Completed        |
| 15     | File Handling, JSON and CSV                            | Completed        |
| 16     | Environment Variables and Secrets                      | Completed        |
| 17     | HTTP Requests and REST API Integration                 | Completed        |
| 18     | Asynchronous Programming: async, await and Event Loops | Exercise Pending |
| 19     | Concurrency: Threading, Multiprocessing and asyncio    | Planned          |
| 20     | Logging, Debugging and Testing with pytest             | Planned          |

## Phase 3 — Python Backend Development

**Goal:** Understand how Python backend services work and retain the ability to build separate Python services when needed.

<badge>Paused</badge>

This phase is currently deprioritized because the primary application backend will use Express.js and TypeScript.

| Lesson | Topic                                          | Status                |
| ------ | ---------------------------------------------- | --------------------- |
| 21     | FastAPI Fundamentals and Routing               | Partially Completed   |
| 22     | Pydantic, Validation and Serialization         | Core Concepts Covered |
| 23     | Dependency Injection and Application Structure | Partially Completed   |
| 24     | Database Integration and SQLAlchemy            | Planned               |
| 25     | Middleware, Lifespan and Background Tasks      | Planned               |

### FastAPI Progress — Resume Point

**Concepts already covered:**

- Creating a FastAPI application.
- Defining API endpoints and HTTP methods.
- Integrating Pydantic models with request bodies.
- Automatic request validation.
- Field constraints using `Field()`.
- Email validation using `EmailStr`.
- FastAPI validation error responses (HTTP 422).
- Dependency Injection using `Depends()`.
- Dependency providers and dependency resolution.
- Dependency caching within a single request.
- Constructor injection and loose coupling.
- Basic nested dependency concepts.

**Remaining work:**

- Complete the pending asynchronous programming exercise.
- Understand nested dependencies and dependency graphs.
- Explore FastAPI-specific asynchronous behavior.
- Learn middleware, application lifespan, and background tasks.
- Explore database integration when a practical use case requires it.

FastAPI can be resumed when a Python backend service becomes useful for a real project.

---

## Phase 4 — Data Processing for AI Engineering

**Goal:** Understand how to prepare, inspect, transform, and validate datasets for AI applications and model customization.

<badge>Completed</badge>

| Lesson | Topic                                           | Status    |
| ------ | ----------------------------------------------- | --------- |
| 26     | NumPy Fundamentals                              | Completed |
| 27     | Pandas Fundamentals                             | Completed |
| 28     | Data Cleaning and Transformation                | Completed |
| 29     | Working with CSV, JSONL and Structured Datasets | Completed |
| 30     | Dataset Preparation for Model Customization     | Completed |
| 31     | Training and Validation Dataset Splitting       | Completed |

## Phase 5 — Large Language Model Fundamentals

**Goal:** Understand the fundamentals of LLMs before building applications around them.

<badge>Completed</badge>

| Topic                                 | Status    |
| ------------------------------------- | --------- |
| Tokens and Tokenization               | Completed |
| Embeddings and Vector Representations | Completed |
| Transformer Architecture              | Completed |
| Attention Mechanism                   | Completed |
| Model Inference and Sampling          | Completed |
| Context Windows and Quantization      | Completed |
| Foundation Models and Model Families  | Completed |

## Phase 6 — Hugging Face and Model Customization

**Goal:** Understand the model ecosystem and learn the fundamentals behind pretrained models, inference, and fine-tuning.

<badge>Completed</badge>

| Topic                                    | Status    |
| ---------------------------------------- | --------- |
| Hugging Face Hub and Transformers        | Completed |
| Hugging Face Datasets                    | Completed |
| Understanding Pretrained Models          | Completed |
| Supervised Fine-Tuning (SFT)             | Completed |
| LoRA and QLoRA Fundamentals              | Completed |
| PEFT                                     | Completed |
| Training Parameters and Evaluation       | Completed |
| Understanding Ollama and Local Inference | Completed |

Practical model customization and larger experiments remain future hands-on milestones.

Deep PyTorch internals and building training infrastructure from scratch are not current priorities.

## Phase 7 — Amazon Bedrock

**Goal:** Understand how to use AWS-managed foundation models and customization capabilities in real applications.

<badge color="success">Up Next</badge>

| Topic                               | Status  |
| ----------------------------------- | ------- |
| Amazon Bedrock Fundamentals         | Next    |
| Foundation Model Inference          | Planned |
| Bedrock APIs and SDK Integration    | Planned |
| Model Customization and Fine-Tuning | Planned |
| S3 Training Data Preparation        | Planned |
| IAM Roles and Permissions           | Planned |
| Custom Model Evaluation             | Planned |
| Bedrock Knowledge Bases             | Planned |
| Bedrock Agents and Guardrails       | Planned |
| Cost, Quotas and Model Selection    | Planned |

**Learning approach:**

The initial learning stage focuses on concepts, architecture, API workflows, and integration examples without requiring an AWS account.

Hands-on AWS implementation will follow when account access is available.

Practical focus:

- Managed foundation-model inference.
- Model selection and supported customization methods.
- Dataset preparation and evaluation.
- IAM permissions and secure AWS integration.
- Integrating Bedrock with Express.js and TypeScript.

## Phase 8 — Retrieval-Augmented Generation (RAG)

**Goal:** Understand and build practical RAG systems.

| Topic                           | Status  |
| ------------------------------- | ------- |
| RAG Architecture                | Planned |
| Document Loading and Processing | Planned |
| Chunking Strategies             | Planned |
| Embeddings                      | Planned |
| Vector Databases                | Planned |
| Similarity Search               | Planned |
| Metadata Filtering              | Planned |
| Hybrid Search                   | Planned |
| Reranking                       | Planned |
| RAG Evaluation                  | Planned |
| Production RAG Architecture     | Planned |

## Phase 9 — MCP and Agentic Engineering

**Goal:** Understand how AI applications interact with tools, external systems, and multi-step workflows.

| Topic                                     | Status  |
| ----------------------------------------- | ------- |
| MCP Architecture: Host, Client and Server | Planned |
| MCP Tools, Resources and Prompts          | Planned |
| STDIO and Streamable HTTP                 | Planned |
| MCP Sessions and Lifecycle                | Planned |
| MCP Authentication and Security           | Planned |
| LLM Tool Calling                          | Planned |
| Agent Architecture                        | Planned |
| State and Memory                          | Planned |
| Multi-step Agent Workflows                | Planned |
| LangGraph Fundamentals                    | Planned |
| Human-in-the-Loop Workflows               | Planned |

## Phase 10 — Production AI Engineering

**Goal:** Build reliable, secure, maintainable AI-powered applications.

| Topic                                           | Status  |
| ----------------------------------------------- | ------- |
| Express + TypeScript AI Integration             | Planned |
| Bedrock Integration in Node.js                  | Planned |
| Streaming LLM Responses                         | Planned |
| RAG Integration with Backend Services           | Planned |
| AI Application Authentication and Authorization | Planned |
| Prompt Injection and AI Security                | Planned |
| Evaluation and Observability                    | Planned |
| Reliability, Retries and Error Handling         | Planned |
| Docker and Deployment                           | Planned |
| Production AI Architecture                      | Planned |

---

# Capstone Project — AI-Powered LMS Assistant

The practical goal of this learning journey is to progressively build an AI-powered Learning Management System assistant.

The project will connect the concepts from Phases 7–10 to a realistic application.

**Planned technology stack:**

- Express.js and TypeScript for the application backend.
- Amazon Bedrock for foundation-model inference.
- Python for data preparation and model experimentation.
- PostgreSQL and vector search for application and retrieval data.
- RAG for answering questions using school documents.
- MCP for connecting AI applications to external tools.
- Agentic workflows for multi-step tasks.
- Docker and AWS for deployment.

**Potential capabilities:**

- Answer questions from students, parents, teachers, and administrators.
- Search school policies and educational documents with references.
- Retrieve authorized student information through backend tools.
- Maintain conversation context and history.
- Integrate external systems through MCP.
- Support controlled multi-step AI workflows.

The project will be developed incrementally as each relevant concept is learned.

---

# Primary Technology Stack

| Area                | Technology                   |
| ------------------- | ---------------------------- |
| Primary backend     | Java, Spring Boot            |
| Application backend | TypeScript, Node.js, Express |
| AI/ML programming   | Python                       |
| AI model platform   | Amazon Bedrock               |
| Data processing     | NumPy, Pandas                |
| Model ecosystem     | Hugging Face                 |
| RAG                 | Embeddings, Vector Databases |
| Agentic engineering | MCP, LangGraph               |
| Database            | PostgreSQL                   |
| Infrastructure      | Docker, AWS                  |

# Learning Philosophy

The objective is to become a strong software engineer who can understand both traditional backend engineering and modern AI systems.

I don't want to learn frameworks just for the sake of knowing them.

I want to understand:

- How things work internally.
- Why particular technologies exist.
- When to use one approach over another.
- How to build maintainable systems.
- How to integrate AI capabilities into real-world applications.
- How to design, evaluate, and operate reliable AI-powered systems.

**The long-term goal is to combine strong backend engineering fundamentals with practical AI engineering skills.**
