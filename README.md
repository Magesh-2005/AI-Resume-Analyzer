# 🤖 AI Resume Analyzer

An AI-powered web application that analyzes a candidate’s resume against a job description and provides a **match score, detected skills, missing skills, and improvement suggestions**.

This project helps job seekers understand how well their resume matches a job role and what skills they should improve.

---

# 🚀 Features

• Upload resume in **PDF format**
• Paste **job description**
• Extract text from resume automatically
• Detect **skills present in the resume**
• Identify **missing skills required for the job**
• Calculate **resume-job similarity score**
• Generate **AI-based improvement suggestions**
• Display **skills comparison chart**

---

# 🧠 Technologies Used

**Programming Language**

* Python

**Libraries**

* Streamlit
* Pandas
* NLTK
* PyPDF2
* Scikit-learn
* Sentence Transformers
* Matplotlib

**Concepts Used**

* Natural Language Processing (NLP)
* Semantic Similarity
* Skill Extraction
* Resume Parsing
* Data Visualization

---

# 📂 Project Structure

```
AI-RESUME-ANALYZER
│
├── app.py
├── requirements.txt
│
├── data
│   └── skills_list.csv
│
└── utils
    ├── resume_parser.py
    ├── similarity.py
    ├── skills_extractor.py
    └── text_preprocessing.py
```

---

# ⚙️ Installation

Clone the repository:

```
git clone https://github.com/Magesh-2005/AI-Resume-Analyzer.git

Move into project directory:

```
cd AI-Resume-Analyzer
```

Install dependencies:

```
pip install -r requirements.txt
```

---

# ▶️ Run the Application

```
streamlit run app.py
```

The application will start locally at:

```
http://localhost:8501
```

---

# 📊 Example Output

**Resume Match Score**

```
70%
```

**Skills Found**

* Python
* SQL
* Power BI
* Pandas
* NumPy

**Missing Skills**

* Machine Learning
* AWS
* Tableau
* Scikit-learn

**AI Suggestions**

* Add Machine Learning projects to your resume
* Include AWS cloud experience
* Mention Scikit-learn usage

---

# 🌐 Deployment

This project can be deployed easily using:

* HuggingFace Spaces
* Streamlit Cloud

---

# 🎯 Future Improvements

• Add LLM-based resume feedback
• Add multiple resume comparison
• Add ATS compatibility scoring
• Improve UI design

---

# 👨‍💻 Author

**Magesh K**

B.Tech – Artificial Intelligence & Data Science
IFET College of Engineering, Villupuram

---

# ⭐ If you like this project

Give it a **star on GitHub ⭐**
