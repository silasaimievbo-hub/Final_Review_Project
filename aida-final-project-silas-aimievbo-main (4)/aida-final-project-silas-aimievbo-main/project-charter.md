# Project charter

- **Project title:** Detecting Knee Valgus in Bodyweight Squats from Phone Video
- **Intended user/team:** Silas Aimievbo (personal trainer and group fitness instructor), and other group fitness instructors who coach form but cannot see every participant at once.
- **Practical question or decision:** Can a computer vision model flag knee valgus (knees caving inward) during a bodyweight squat from phone video well enough that a trainer could use it to review classes and target form feedback? The decision it informs is who needs a form check-in, who is ready to progress or regress, and how to prioritize coaching attention in a group class.
- **Project boundary:** One movement (bodyweight squat), one error (knee valgus), phone video at 1080p or 4K, front and 45-degree views, no faces in frame. 50–150 short clips (5–10 seconds, 1–3 reps each), plus any approved public data.
- **What is outside scope:** Other movements (RDL, plank, push-ups, lunges, chest press, floor press); other errors (heels lifting, back rounding, shoulder position); real-time detection during a live class; any client-facing app or automated coaching; training a large custom model from scratch if pose estimation alone is sufficient.
- **Shared inputs:** None — this is a single-course project (AIDA 2154 only).
- **Course contributions:** AIDA 2154 only.
- **Proposal status:** Approved as submitted (see `README.md`).
- **Plan updates:** Initial charter written from the approved proposal. Any change to the main question or expected result will be emailed to the instructor first.
- **Target finish:** End of Week 15 (final package due in D2L December 7, 2026).
