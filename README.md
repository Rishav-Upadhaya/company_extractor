
# **Company Information Extraction System**

## **Overview**

This project is an **AI-powered company data extraction pipeline** that processes large text documents, identifies company-related details, and exports them into a **structured CSV format**.
It uses **LangChain**, **Google Gemini**, and **Pydantic models** to ensure clean, validated, and structured output.

### **Core Capabilities**

* Extracts:

  * **Company Name** (full official name)
  * **Founding Date** (normalized to `YYYY-MM-DD`)
  * **Founders** (as a list of names)
* Handles **date variations** and missing day/month gracefully
* **Processes multiple paragraphs** with rate limiting to avoid API throttling
* Exports results to **CSV** with proper formatting

---

## **Architecture**

### **Modules**

| File                       | Responsibility                                                         |
| -------------------------- | ---------------------------------------------------------------------- |
| `state/models.py`          | Defines **Pydantic models** for validated company data                 |
| `utils/systemprompt.py`    | Defines **LLM prompt templates** and JSON parser for structured output |
| `tools/extraction_tool.py` | Tool to **extract companies from a paragraph**                         |
| `tools/csv_tool.py`        | Tool to **save extracted companies to CSV**                            |
| `agents/company_agent.py`  | Main orchestration logic for extraction & saving                       |
| `llm/gemini.py`            | Configures **Google Gemini LLM** with rate limiting                    |
| `main.py`                  | Entry point: creates sample data & runs the pipeline                   |

---

## **Workflow**

1. **Read Input**

   * Loads essay/text from `database/data.txt`

2. **Process Paragraphs**

   * Splits text into paragraphs
   * Filters irrelevant sections
   * Passes each to **Gemini LLM** with structured prompt

3. **Extract Company Info**

   * Validates and parses into `CompanyInfo` objects

4. **Save to CSV**

   * Writes into `company_info.csv` with serial number, name, date, and founders

---

## **Tech Stack**

* **Python 3.10+**
* **LangChain** – LLM orchestration
* **Google Gemini** – AI model for text analysis
* **Pydantic** – Data validation & parsing
* **dotenv** – Secure environment variable handling

---

## **Installation**

```bash
# Clone repository
git clone https://github.com/Rishav-Upadhaya/company-extractor.git
cd company-extractor

# Install dependencies with uv
uv pip install -r requirements.txt

```

---

## **Environment Variables**

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_google_gemini_api_key
```

---

## **Usage**

```bash
# Run the pipeline
uv run mainsrc/main.py

```

Expected output:

* **Console logs** showing paragraph-by-paragraph extraction
* **`company_info.csv`** file with structured company data

---

## **Example Output**

**CSV (`company_info.csv`)**

```csv
S.N.,Company Name,Founded in,Founded by
1,The Coca-Cola Company,1886-05-08,"['Dr. John Stith Pemberton']"
2,Sony Corporation,1946-05-07,"['Masaru Ibuka', 'Akio Morita']"
...
```

---

## **Extensibility**

* Replace `database/data.txt` with any large corporate history text
* Extend `state/models.py` for additional fields (e.g., Headquarters, Industry)
* Swap `Google Gemini` in `llm/gemini.py` with **OpenAI GPT** or other LLMs

---

## **Error Handling**

* **API Rate Limits** – Automatic delay between requests
* **Invalid JSON** – Uses `JsonOutputParser` for strict schema parsing
* **Missing Fields** – Defaults for incomplete data (e.g., "YYYY-01-01")

---

## **Requirements**

`requirements.txt`

```txt
langchain>=0.1.0
langchain-google-genai>=1.0.0
python-dotenv>=1.0.0
pydantic>=2.0.0
```
