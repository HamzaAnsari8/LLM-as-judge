# 🧠 LLM-as-Judge using LangChain

A production-style LLM evaluation system where multiple models compete and a judge model evaluates their responses.

---

## 🚀 Overview

This project simulates a real-world LLM benchmarking system:

- Two LLMs generate answers (LLM A & LLM B)
- A Judge LLM (Gemini) evaluates both responses
- The system selects a winner based on quality

---

## ⚙️ Tech Stack

- LangChain – LLM orchestration  
- Groq API – Fast inference (LLM A & B)  
- Google Gemini – Judge LLM  
- Python – Core logic  

---

## 📂 Project Structure

LLM-AS-JUDGE/
│
├── agents/
│   ├── competitor.py
│   ├── judge.py
│
├── utils/
│   ├── prompts.py
│
├── main.py
├── requirements.txt
├── .env
└── README.md

---

## 🧠 How It Works

1. User question is passed to both LLMs  
2. Each LLM generates a response  
3. Judge LLM evaluates based on:
   - Correctness
   - Clarity
   - Relevance
   - Completeness (without bias toward length)  
4. Judge returns structured JSON:

{
  "winner": "A",
  "reason": "More complete and clear explanation"
}

---

## ▶️ How to Run

1. Clone the repository

git clone https://github.com/your-username/llm-as-judge-langchain.git
cd llm-as-judge-langchain

2. Install dependencies

pip install -r requirements.txt

3. Create .env file

GROQ_API_KEY=your_groq_api_key
GOOGLE_API_KEY=your_gemini_api_key

LLM_A=llama-3.3-70b-versatile
LLM_B=openai/gpt-oss-20b
JUDGE_LLM=gemini-1.5-flash

4. Run the project

python main.py

---

## 📊 Example Output

QUESTION: What is Docker and why is it used?

Winner: A  
Reason: More complete and technically accurate explanation  

----------------------------------------

FINAL SCORES  
LLM A: 4  
LLM B: 1  

🏆 Winner: LLM A

---

## 🔍 Features

- Multi-LLM comparison  
- Bias-controlled evaluation  
- Structured JSON judging  
- Dynamic model switching via .env  
- Error handling for LLM responses  

---

## ⚠️ Important Notes

- .env file is not uploaded (contains API keys)  
- Use valid Groq-supported models  
- Judge model uses Gemini via langchain-google-genai  

---

## 🚀 Future Improvements

- Score-based judging (1–10 scale)  
- Multi-judge voting system  
- Streamlit UI dashboard  
- Leaderboard tracking  
- Benchmark dataset testing  

---

## 💡 Learning Outcomes

- LLM orchestration with LangChain  
- Prompt engineering  
- Handling LLM output inconsistencies  
- Building AI evaluation pipelines  

---

## 📌 Author

Hamza Ansari

## ⭐ If you like this project

Give it a star on GitHub ⭐