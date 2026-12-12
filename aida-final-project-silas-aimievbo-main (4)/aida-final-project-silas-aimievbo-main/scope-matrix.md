# Project scope matrix — Silas Aimievbo

Use one row for each course. For an approved course, start with your proposal and improve the plan as you learn more. Update this table when the question, data, method, or expected result changes. Save important versions in Git and add a short note about each change. If no proposal is listed for a course, submit one through D2L. If the assignment is closed, email your instructor.

| Course | Course outcome or project component | User and decision | Bounded question | Data and permission/source | Method or tool | Evidence/output | How success or quality will be checked | Main limits/risks | Course folder and D2L submission |
|---|---|---|---|---|---|---|---|---|---|
| AIDA 2154 | Computer-vision project with documented data, reproducible work, evaluation, limitations, responsible-use analysis, and a recommendation. | Silas Aimievbo (trainer) and other group instructors. Decision: who needs a form check-in, who is ready to progress/regress, how to prioritize coaching attention. | Can a CV model detect knee valgus during a bodyweight squat from phone video well enough to be useful for coaching? | Self-recorded video (own body now; consenting clients only if instructor approves). Approved public squat dataset if available and approved. | Pose estimation (e.g., MediaPipe or OpenPose) and/or classification; simple baseline first. | Labeled clip inventory; pose-estimation baseline; model or classifier; evaluation on held-out clips; error/slice analysis; representative failures. | Precision and recall on held-out clips compared to a human baseline; error analysis on false positives and false negatives. | Small dataset; subjective labeling; camera angle and lighting; poor generalization to other body types; privacy and consent. | `courses/AIDA-2154/`; use the current D2L final-project assignment. |

## Shared project context (if applicable)

- **Working project title:** Detecting Knee Valgus in Bodyweight Squats from Phone Video
- **Shared practical problem:** As a group fitness instructor, I cannot see every participant's squat form at once. I missed a form error once that led to a member's shoulder pain. I want a way to review form after class and target coaching feedback.
- **Project boundary:** Bodyweight squat, knee valgus only, phone video, 50–150 short clips, no faces.
- **What is outside scope:** Other movements, other errors, real-time detection, client-facing app, large custom model from scratch.
- **Shared inputs:** None — this is a single-course project.
- **Integration point:** Not applicable — single course.
- **Completion by end of Week 15:** Labeled dataset, working pose-estimation or classification pipeline, evaluation on a held-out split, error/slice analysis, model/data card, responsible-use review, bounded recommendation.

## Feedback and changes

Use this table to note guidance you receive and the step you take in response. Continue with planning and small feasibility checks using data you are allowed to use. Add any feedback you receive and the action you take.

| Date | Course | Feedback received | What I will do next |
|---|---|---|---|
| 2026-11-13 | AIDA 2154 | Proposal approved as submitted. | Record test clips; email Jomis with data-permission questions. |
