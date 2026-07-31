# Futures First Interview Handbook — Rahul Chaudhary

A tailored, 126-page interview preparation handbook for the **Futures First (Hertshten Group)
Financial Market Intern** role, built from Rahul Chaudhary's actual resume (TradeLab AI, Deal Hunt,
GATE aptitude, AI-automation internship) and the real internship profile.

## The deliverable

- **`Futures_First_Interview_Handbook_Rahul_Chaudhary.pdf`** — the finished handbook (open this).

## Contents (14 sections)

1. Futures First company analysis + derivatives explained from zero
2. The job role, broken down (daily work + skill stack)
3. Resume-based questions (every line, tailored)
4. Project deep-dive: TradeLab AI & Deal Hunt (beginner → expert)
5. Finance & markets (beginner → interview level)
6. Quantitative aptitude with full solutions (tuned to the fast quant test)
7. Technical questions (Python, SQL, DBMS, OS, CN, OOP, DSA, React/Node, system design)
8. HR questions with strong sample answers
9. 100 behavioral questions (STAR)
10. Stress interview (challenge / interrupt / cross-question)
11. Full mock interview (start to finish)
12. Weakness analysis & what to learn before the interview
13. High-probability questions, ranked (Top 50 × 6 categories)
14. One-day revision guide + **Top 200** highest-probability questions

## Rebuild the PDF

```bash
pip install weasyprint
python3 build_pdf.py
```

Source: `handbook.html` (single self-contained HTML file with print CSS).
Fonts: `./fonts` (DejaVu Sans — bundled so stars/arrows/₹ symbols render). The PDF embeds fonts,
so the PDF is portable even though the HTML references local font paths.

> Note: Project (Section 4) questions are based on the resume's stated tech stack and features,
> since the project source code was not available in this repo. Push the TradeLab AI / Deal Hunt
> code here to deepen those questions further.
