# Planning Document

> Complete this document **before writing any code**. This is part of the evaluation.
> Your intent here will be compared against what you actually built in `docs/architecture.md`.

---

## Tech Stack

**Framework / Language:**

Python + Streamlit
> Why did you choose this stack?

I chose Python and Streamlit because they allow rapid development of a data-driven web application with minimal setup. Since the focus of this project is on data analysis, forecasting, and decision-making rather than complex frontend engineering, Streamlit provides a simple and effective way to build an interactive interface. It also integrates well with data science libraries like Pandas and Plotly, which are essential for this project.

**Key Libraries:**

- Pandas - data cleaning and manipulation
- NumPy - numerical operations
- Plotly - interactive visualizations
- Scikit-learn - simple forecasting (linear regression)
- Requests - API data fetching
- OpenAI (or compatible LLM API) - AI-generated insights


**AI Provider:**

> Which AI provider are you using and why?

I plan to use an OpenAI-compatible API to generate investment insights based on real-time KPI and forecast data. The goal is not just to add a chatbot, but to create a feature that translates data into meaningful business recommendations. This aligns with the requirement of using AI to enhance decision-making rather than just presenting raw data.
If API access becomes limited, I will implement a rule-based fallback summary to ensure the system remains functional.

---

## Phases & Priorities

> How are you breaking the time before the April 12 deadline into phases? What are you building first and why?

| Phase | Target Dates | Goals |
|-------|-------------|-------|
| 1 | Day 1–2 | Set up project, fetch data from EIA API, clean and structure dataset |
| 2 | Day 2–3 | Build forecasting logic, implement KPI calculations, basic Streamlit UI |
| 3 | Day 4–5 | Add AI summary feature, improve UI/UX, deploy app, complete documentation |

---

## What I'll Cut If Time Is Short

> Be honest. What's the first thing you'd drop, and what's the last?

If time becomes limited, I will prioritize completing all Tier 1 requirements first.

First things I would cut:

- Advanced UI styling
- Sensitivity analysis
- Excel export functionality

Last things I would cut:

- Forecasting feature
- Projected Production KPI
- AI-generated insights

The goal is to ensure the system remains functional and meets all core evaluation criteria.

---

## Open Questions / Risks

> Any uncertainties or technical risks you've identified upfront?

- EIA API structure may require adjustments depending on data format and availability
- Forecasting accuracy may vary depending on data consistency across regions
- AI responses must be carefully structured to avoid vague or generic outputs
- Deployment issues (API keys, environment variables) may require troubleshooting
- Time constraint: balancing feature depth vs completion of all required components
