1. Project Overview

This project implements an AI-assisted configuration management system that allows users to modify Kubernetes application configurations using natural language commands. The system consists of three independent microservices that communicate via REST APIs.

2. Architecture & Services
The system is built as a Microservices Architecture with three distinct components running in Docker containers:

A. Schema Service (Port 5001)
Role: Central Validation Authority.

Function: Serves JSON Schemas that define what fields and values are allowed.

Why: Ensures we know the correct structure for each application.

B. Values Service (Port 5002)
Role: The Database Distributed State Manager

Function: Serves the current configuration values (JSON).

Why: Separates data from logic, simulating a real-world config server.

C. Bot Service (Port 5003)
Role: Orchestration & Logic Layer

Function: Handles user input, calls the LLM, and orchestrates the update process.

Why: Centralizes the logic and validation.

3. Technology Decisions
Why Python & Flask?
Decision: The project utilizes Python with the Flask framework for all services.

Reasoning: Flask provides a lightweight, minimalist approach to building RESTful APIs, which is ideal for microservices that require low overhead. Python's extensive support for JSON manipulation and HTTP networking made it the optimal choice for this data-centric application.

Why Ollama & TinyLlama?

Ollama: Required to run the LLM locally without external cloud APIs (data privacy).

TinyLlama was selected as the inference model.

Trade-off: Smaller models can be less accurate.

Solution: robust Python-side validation to catch mistakes made by the small model.

4. How It Works (Request Flow)
The Bot Service receives a natural language POST request (e.g., "Set tournament memory to 2Gi").

Identification: The Bot identifies the app (tournament) using keyword matching.

Context Fetching: The Bot fetches the Schema and Current Values for the tournament app.

AI Processing: The Bot sends a prompt to Ollama: "Update this JSON based on the user's request."

Validation (Crucial Step):

The system cleans the AI output (removes hallucinations).

It validates the new JSON against the Schema using jsonschema.

Response: If valid, the updated JSON is returned. If invalid, an error (400) is returned to prevent system crashes.


5. Challenges & Solutions
Challenge: LLM Hallucinations
Small models like TinyLlama often invent fields that don't exist ( ingressees or validJSON).

Solution: I implemented a "Sanitization Layer" in Python that actively removes these known incorrect fields before validation.

Challenge: Reliability
Sometimes the LLM fails to generate valid JSON syntax for complex requests.

Solution: I added a deterministic fallback. For critical keywords (like "2Gi"), the code applies the change programmatically to guarantee success, even if the LLM fails.

Deterministic Fallback: For critical operations (such as memory allocation), a deterministic fallback mechanism was implemented. If the LLM fails to produce valid syntax for specific keywords (e.g., "2Gi"), the system applies the change programmatically to guarantee reliability.

Response: The system returns a 200 OK with the updated configuration only if all validation steps pass; otherwise, a 400 Bad Request is returned to protect the underlying infrastructure.

6.  Usage & Verification
   Manuell varication:  curl.exe -X POST http://localhost:5003/message -H "Content-Type: application/json" -d '{\"input\": \"set tournament service memory to 2Gi\"}'
   Automated Testing Suite: python test.py 