# shl-assessment-recommendation-api
<!DOCTYPE html>
<html>
<head>
<title>SHL Assessment Recommender (Conversational AI API)</title>
</head>

<body>

<h1>SHL Assessment Recommender (Conversational AI API)</h1>

<p>
This project is a FastAPI-based conversational AI system that recommends SHL assessments based on recruiter input.
It simulates an intelligent hiring assistant that understands job requirements and suggests suitable assessments.
</p>

<h2>Introduction</h2>

<p>
The goal of this project is to build an API that can understand recruiter queries, ask clarifying questions,
and recommend relevant SHL assessments using a rule-based retrieval system similar to RAG (Retrieval Augmented Generation).
</p>

<h2>Methodology</h2>

<p>The following steps were used to build the system:</p>

<ul>
<li><b>Data Collection:</b> SHL assessment catalog stored in JSON format.</li>

<li><b>Input Processing:</b> User messages are received via FastAPI POST endpoint.</li>

<li><b>Clarification Handling:</b> If input is incomplete, system asks follow-up questions.</li>

<li><b>Retrieval System:</b> Keyword-based matching is used to find relevant assessments.</li>

<li><b>Scoring Mechanism:</b> Each assessment is assigned a score based on keyword matches.</li>

<li><b>Ranking:</b> Assessments are sorted by relevance score.</li>

<li><b>Comparison Logic:</b> Top assessments are compared using rule-based reasoning.</li>

<li><b>Evaluation:</b> Test cases are used to measure accuracy of recommendations.</li>
</ul>

<h2>API Endpoints</h2>

<h3>1. Health Check</h3>
<p><b>GET /health</b></p>
<p>Returns system status.</p>

<pre>
{
  "status": "ok"
}
</pre>

<h3>2. Chat Endpoint</h3>
<p><b>POST /chat</b></p>
<p>Accepts recruiter queries and returns SHL assessment recommendations.</p>

<pre>
Request:
{
  "messages": [
    {
      "role": "user",
      "content": "Need personality test for manager role"
    }
  ]
}
</pre>

<pre>
Response:
{
  "reply": "Here are recommended SHL assessments.",
  "recommendations": [
    {
      "name": "OPQ32r",
      "description": "Personality assessment.",
      "test_type": "P"
    }
  ],
  "comparison": {},
  "conversation_history": [],
  "end_of_conversation": true
}
</pre>

<h2>Code Explanation</h2>

<p>This project is built using Python and FastAPI.</p>

<ul>
<li><b>FastAPI:</b> Used to create REST API endpoints.</li>
<li><b>Pydantic:</b> Used for request validation.</li>
<li><b>JSON:</b> Used as the SHL assessment database.</li>
</ul>

<p>The system performs:</p>

<ul>
<li>Message parsing from recruiter input</li>
<li>Keyword matching against SHL catalog</li>
<li>Score calculation for relevance</li>
<li>Sorting and ranking of results</li>
<li>Optional comparison between top results</li>
</ul>

<h2>Evaluation</h2>

<p>The model is evaluated using test cases that measure:</p>

<ul>
<li>Accuracy</li>
<li>Precision</li>
<li>Recall</li>
<li>Recommendation relevance</li>
</ul>

<p>Example output:</p>

<pre>
Input: Need personality test for manager role
Expected: OPQ32r, personality
Match: True

FINAL RESULT:
Accuracy: 1.0
Precision: 1.0
Recall: 1.0
</pre>

<h2>Results</h2>

<p>
The system successfully returns relevant SHL assessments based on user input and achieves high evaluation accuracy.
</p>

<h2>Conclusion</h2>

<p>
This project demonstrates a conversational AI system for HR Tech use cases.
It shows how rule-based retrieval and scoring can be used to simulate RAG-like recommendation systems.
</p>

<h2>Technologies Used</h2>

<ul>
<li>Python</li>
<li>FastAPI</li>
<li>Pydantic</li>
<li>JSON</li>
</ul>

<h2>Status</h2>

<p>
✔ API Functional<br>
✔ Recommendation System Working<br>
✔ Evaluation Completed<br>
✔ Ready for Submission
</p>

</body>
</html>
