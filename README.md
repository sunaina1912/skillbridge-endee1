🚀 SkillBridge-Endee: AI-Powered Q&A with Endee
📋 Project Title & Pitch
SkillBridge-Endee is a Q&A platform powered by Endee, a high-performance retrieval engine optimized for hybrid search (keyword + vector) and AVX2-accelerated filtering.
It combines FastAPI (backend) and React (frontend) to deliver a seamless, scalable AI chat experience.

🏗️ Architecture Diagram


🔍 Why Endee?

- Hybrid Search: Combines keyword and vector search for better relevance.
- AVX2 Optimization: Faster filtering on modern CPUs.
- Scalability: Handles large datasets efficiently.
- Open-Source: MIT-licensed, with a focus on community-driven improvements.

🛠️ Tech Stack
ComponentTechnologyBackendFastAPI, Uvicorn, Endee, OpenAIFrontendReact, Vite, TailwindCSSDatabaseEndee (hybrid search engine)APIREST (FastAPI)

🔧 Setup Instructions
1️⃣ Clone & Fork
bashDownloadCopy codegit clone https://github.com/sunaina1912/skillbridge-endee.git
cd skillbridge-endee
2️⃣ Install Endee
bashDownloadCopy codepip install endee
3️⃣ Ingest Data
bashDownloadCopy codepython scripts/ingest.py
4️⃣ Run Backend
bashDownloadCopy codecd backend
uvicorn app:app --reload --port 8000
5️⃣ Run Frontend
bashDownloadCopy codecd frontend
npm install
npm run dev -- --port 5173

📡 API Reference
EndpointMethodDescription/api/queryPOSTSubmit a question to Endee/api/healthGETCheck backend status

📸 Screenshots / Loom Link

(Add a Loom link here if available)

🚀 Future Work

- Multi-Model Support: Allow switching between OpenAI, Mistral, etc.
- Rate Limiting: Add API throttling.
- User Auth: Secure endpoints with JWT.

📜 License + Trademark
This project is licensed under the MIT License.
Endee is a trademark of its respective owners



🌀 Runtime Flow — What Happens When a User Asks a Question?
1. 🧑‍💻 User Interaction

* The user types a question into the React frontend (running on Vite at http://localhost:5173).
* The UI keeps the conversation state (previous questions/answers) so it can send full context with the request.

2. 🔗 Frontend → Backend (FastAPI)

* The UI makes a POST to http://localhost:8000/api/query.
* Payload typically includes:

question
Optional history or chat context
User options (like temperature, top-k, etc.)



3. 🧠 Backend Processing (FastAPI)
This is where most of the work happens:
a. Validation & Prep

* FastAPI validates the schema, logs the user request, and ensures required fields are present.

b. Retrieve Context with Endee

* The backend queries Endee’s hybrid index:

Uses keyword + vector search in the same request.
Can apply metadata filters (like document type, tags, etc.).
Fetches top-k documents/snippets with metadata.



c. Prompt Assembly

* The backend converts the retrieved chunks into a structured prompt:

Includes system instructions,
Relevant context chunks,
The user question,
And prior conversation history.



d. LLM Invocation (OpenAI or others)

* FastAPI sends the assembled prompt to the OpenAI API (or any big-brain model you configure).
* Handles latency, retries, token limits, etc.
* Can stream tokens back to the client for faster UI feedback (if you enable streaming).

4. 📦 Backend → Frontend

* The backend packages the LLM response (answer text, referenced sources, raw Endee hits, etc.) into JSON.
* Sends it back to the frontend via the same /api/query response.

5. 🖥️ Frontend Rendering

* UI renders the assistant answer, including any citations/snippets.
* Conversation state is updated so future requests include history.
* Optional extras: highlighting sources, copying answers, etc.


🔁 Support Services (Optional but Useful)
ServicePurposeAuth / API Key MiddlewareLock down the backend routes and LLM API usage.Tracing / LoggingMonitor query latency, top-k result quality, token usage.Rate LimitingPrevent API abuse and runaway cost.Queue / WorkersEventually useful if you add heavy pre- or post-processing.

⚙️ Data Contracts

* All frontend → backend requests use JSON, via /api/query.
* Backend returns structured JSON (typically: answer, sources, chunks, metadata, etc.).
* Endee returns hybrid search payloads with text, scores, embeddings, and tags.


