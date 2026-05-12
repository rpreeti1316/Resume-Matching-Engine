# Resume Matching Engine — Redrob AI Campus Hackathon

An AI-powered Resume Matching Engine built for the Redrob AI Campus Hackathon. This program ranks candidates against specific Job Descriptions using TF-IDF and Cosine Similarity, using only Python standard libraries.

## 🚀 Features
- **Skill Normalization**: Handles noisy resume data using a predefined `SKILL_ALIASES` mapping.
- **TF-IDF Vectorization**: Manually computes Term Frequency and Inverse Document Frequency for resume skills.
- **Cosine Similarity**: Ranks candidates based on the mathematical similarity between their skills and the JD requirements.
- **Redrob AI Integration**: Built with staged prompts using [Redrob AI](https://redrob.ai) as the coding assistant.

## 🛠️ Technical Constraints
- **Language**: Python 3.x
- **Libraries**: Only standard libraries (`math`, `collections`, `re`). **No external dependencies** (no numpy, pandas, or scikit-learn).

## 📂 Project Structure
- `resume_matcher.py`: The core engine containing all data, normalization logic, and ranking algorithms.
- `redrob ps.pdf`: The original problem statement and requirements.

## 🏃 How to Run
1. Ensure you have Python 3 installed.
2. Clone the repository:
   ```bash
   git clone https://github.com/rpreeti1316/Resume-Matching-Engine.git
   ```
3. Run the engine:
   ```bash
   python resume_matcher.py
   ```

## 📊 Final Results
The engine outputs the top 3 matching candidates for each JD:
- **JD-1 (ML Engineer)**: Sneha Patel, Karan Mehta, Arjun Sharma
- **JD-2 (Backend Engineer)**: Rahul Gupta, Ananya Krishnan, Deepika Rao
- **JD-3 (Frontend Engineer)**: Aditya Kumar, Priya Nair, Ananya Krishnan
