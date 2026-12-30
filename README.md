# UniReach AI

**An AI-supported platform that helps a university find, reach and guide international students.**

🏆 **1st place overall** at the first AI Hackathon in Kouvola, Finland (27–29 April 2026)

Also recognised for:
- Best Presentation
- Best Usage of AI
- Clarity and Transparency in Data and AI Application

## Team Unireach

- **[Leila Baratlou](https://github.com/Leilabtl)**: solution architect and implementer
- **[Mohsen Jedi](https://github.com/Mohsenjedi)**
- **Ehsan Khosravi**

We designed and built this project together during the hackathon.

![Market intelligence view with sample data](docs/market-intelligence.png)

## The problem

Finnish universities need international students while their budgets are shrinking. Recruitment teams have to decide which countries to focus on, which channels to use there, and how to answer every applicant in time. The case for this prototype was South-Eastern Finland University of Applied Sciences (Xamk).

## The solution

UniReach AI connects four steps, each handled by its own agent:

| Step | What it does |
|---|---|
| **Market intelligence** | Scores countries for each field of study, using weighted indicators such as student mobility, youth population, GDP and English proficiency |
| **Marketing strategy** | Suggests channels and messages for each country, including radio and SMS where internet access is limited |
| **Lead routing** | Sends each interested student to the right department, based on the chosen field of study |
| **Admissions chat** | Answers questions about fees, scholarships, housing and entrance exams |

![Admin dashboard with sample data](docs/admin-dashboard.png)

An admin dashboard brings the results together, with an ethical recruitment checklist covering transparency, fair practice and student protection.

## What is real and what is simulated

This is a hackathon prototype, not a system in use.

- **Country indicators are simulated.** The design names the World Bank indicators to use, but the demo generates sample values. Labels such as "Live data" in the interface are part of the demo.
- **The strategy and chat agents** can run on AutoGen with an OpenAI API key. Without a key they return prepared answers.
- **Lead routing** follows keyword rules, and notifications are simulated.

Scores from the demo should not be used for real recruitment decisions.

## Technology

- **Frontend:** Next.js, React, TypeScript
- **Backend:** Python, FastAPI, SQLAlchemy
- **Agents:** AutoGen

## Run it locally

You need Node.js and Python 3.10 or later.

```bash
git clone https://github.com/Leilabtl/unireach-ai.git
cd unireach-ai
```

Backend:

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Frontend, in a second terminal:

```bash
cd unireach-ai
npm install
npm run dev
```

Then open http://localhost:3000.

## Next steps

- Connect the scoring model to the live World Bank API
- Test the country scores against real application data
- Check the scoring for unfair treatment of countries and applicant groups
