# 🛡️ AEGIS Intelligence
### Real-Time Financial Fraud Detection & Compliance-Aware RAG

![Aegis Dashboard](frontend/public/dashboard-preview.png)

> **Winner of the [Insert Hackathon Name] Hackathon** 🏆  
> *Processing financial streams in milliseconds, enforcing regulation with AI.*

---

## ⚡ The Problem
Financial institutions lose **$30B+ annually** to fraud. Traditional systems are:
1.  **Too Slow:** Batch processing means fraud is caught *after* the money is gone.
2.  **Rigid:** Static rules fail to catch complex, evolving money laundering schemes.
3.  **Disconnected:** Compliance teams verify rules manually, disconnected from the live transaction stream.

## 💡 The Solution: Aegis
Aegis is a **next-generation financial security platform** that combines:
-   **Pathway Streaming Engine**: For sub-second anomaly detection.
-   **RAG (Retrieval Augmented Generation)**: To cross-reference suspicious transactions with live regulatory documents (AML/KYC policies).
-   **Explainable AI**: Every alert comes with a citation-backed reason, not just a score.

---

## 🚀 Key Features

### 🔴 True Real-Time Processing
Ingests transaction streams (JSON/Kafka) and detects high-risk patterns (Structuring, Sanctioned Jurisdictions) in **<50ms**.

### 🧠 Compliance-Aware RAG
Unlike standard fraud models, Aegis reads your **PDF/Text policy documents**. When it flags a transaction, it retrieves the exact clause violated and explains *why* using an LLM.

### 💎 Premium Operator Dashboard
A "Minority Report" style interface built with **Next.js** and **Glassmorphism UI** for real-time monitoring.

---

## 🛠️ Architecture

```mermaid
graph LR
    A[Transaction Stream] -->|JSON/Kafka| B(Pathway Engine)
    C[Regulatory Docs] -->|Embeddings| D[Vector Store]
    B -->|Query Context| D
    B -->|Risk Logic| E{Fraud?}
    E -->|Yes| F[LLM Analysis]
    D -->|Context| F
    F -->|Alert + Citation| G[Next.js Dashboard]
    E -->|No| H[Safe Stream]
```

## 💻 Tech Stack
-   **Backend Core**: [Pathway](https://pathway.com/) (Python ETL)
-   **Frontend**: Next.js 14, TailwindCSS, Framer Motion
-   **AI Agent**: OpenAI GPT-4 / Gemini (via `ai_manager.py`)
-   **Data Source**: Synthetic Financial Stream Generator (Faker)

## ✨ New Features
-   **3D Threat Globe**: Real-time visualization of transaction flows.
-   **AI Investigator**: Auto-drafts follow-up emails and explains fraud reasons.
-   **Verification Portal**: Secure external link for customer transaction verification.

---

## 🏁 Getting Started

### Prerequisites
-   Python 3.10+
-   Node.js 18+
-   OpenAI API Key (Optional for RAG)

### Installation

1.  **Clone the Repo**
    ```bash
    git clone https://github.com/yourusername/aegis.git
    cd aegis
    ```

2.  **Install Dependencies**
    ```bash
    # Backend
    pip install -r requirements.txt
    
    # Frontend
    cd frontend
    npm install
    cd ..
    ```

3.  **Run the System**
    ```bash
    # Windows
    start_all.bat
    
    # Linux/Mac
    python stream_generator.py &
    python app.py &
    cd frontend && npm run dev
    ```

4.  **Open Dashboard**
    Visit `http://localhost:3000`

---

## 🔮 Future Roadmap
- [ ] Direct Kafka Connectors for SWIFT/SEPA integration.
- [ ] Graph Neural Networks (GNN) for ring-fencing detection.
- [ ] Automated SAR (Suspicious Activity Report) generation for regulators.

---

Made with 💙 by **Lalit** for the Future of Quant Finance.
