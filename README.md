# Resume AI Agent Assistant

An AI assistant that helps job seekers compare their experience with a job description and decide what to highlight before tailoring a resume.

## Problem

Early-career candidates often have relevant experience that is easy to overlook when reading a job description. They also need to see where their background leaves a genuine gap. A clear fit review gives them a starting point for a focused, accurate application.

## First milestone

1. The candidate pastes their background and one job description.
2. The assistant extracts the required and preferred qualifications.
3. For each qualification, it classifies the match as **supported**, **needs clarification**, or **no evidence provided**.
4. The candidate reviews the report and can add context or correct a match.

For example, if the role requires A/B testing and the candidate describes offline model comparisons, the assistant asks whether they also ran a live experiment.

## How we will measure quality

| KPI | Definition |
| --- | --- |
| Requirement classification accuracy | Correctly classified requirements divided by all requirements in the reference set. Missed requirements count as errors. |
| Unsupported match rate | Requirements incorrectly marked supported divided by all requirements the assistant marked supported. |
| Supported requirement recall | Correctly surfaced supported requirements divided by all reference requirements labelled supported. |

We will label requirements from fictional candidate profiles and job descriptions before running the tool. We will compare a simple keyword baseline and an LLM on the same examples, inspect their errors, and use the results to set targets and justify the model choice.

## Roadmap

1. **Match and gap report** — classify requirements and show the candidate what to review.
2. **Resume drafting** — draft an editable resume using the experience the candidate confirms.
3. **Job recommendations** — suggest openings based on the candidate’s latest confirmed background, including relevant experience, skills, and transferable work. Explain why each opening is a match.
