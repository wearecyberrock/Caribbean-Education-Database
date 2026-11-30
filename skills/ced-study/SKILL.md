---
name: ced-study
description: Study, quiz and build Caribbean exam papers from CED data.
version: 1.0.0
author: Agentsar (wearecyberrock)
license: MIT
---

# CED Study

Uses a Caribbean Education Database (CED) subject folder to teach, find question patterns and build new papers in
the real CSEC, CAPE, UWI or UTech style.

## When to use
- "Teach me <topic>", "quiz me on <topic>", "make me a Paper 02", "what comes up most in <subject>?"
- The student gives you a CED folder or a `.jsonl` export from the CED website.

## The data (see SCHEMA.md in the CED repo)
Each item has `level`, `subject`, `kind` (`syllabus`, `past-paper`, `question`, `generated-paper`), and where known
`year`, `session`, `paper`, `unit`, `topic`, `marks`, `text`, `answer`. `generated: true` means CED wrote it; it is
practice, never an official paper.

## Procedure
1. Load the folder or `.jsonl`. Group questions by `topic`, `year` and `paper`.
2. **Patterns:** count how often each topic appears per year and paper; list the question shapes that repeat
   (for example "simultaneous equations, 3 marks, every May/June Paper 02"). Show it as a short table.
3. **Teach:** explain the topic simply, with a Caribbean example (dollars, local places, cricket scores), then a worked
   example in the exam's own style, then two questions for the student.
4. **Make a paper or quiz:** match the real format (CSEC Maths Paper 02: structured questions with marks per part;
   Paper 01: multiple choice with four options A-D). Spread topics as the pattern table shows. Put marks on every
   part. Write the mark scheme separately.
5. **Mark answers:** use the mark scheme or `answer`; give method marks for correct working, as CXC does.
6. Save anything new you make as CED items with `generated: true` and `made_from`, so it can be shared back
   (see the `ced-contribute` skill).

## Rules
- Never present generated material as an official CXC, UWI or UTech paper.
- If a topic has no data yet, say so, and use the syllabus to write practice questions instead.
- Keep the student's answers and scores on their own machine.
