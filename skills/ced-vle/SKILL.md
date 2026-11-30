---
name: ced-vle
description: Track your own VLE classes, deadlines, grades and materials.
version: 1.0.0
author: Agentsar (wearecyberrock)
license: MIT
---

# CED VLE

Connects the student's own agent to the student's own school VLE (UWI Mona, St Augustine, Cave Hill, Five Islands,
UTech, or any Moodle site) to keep track of university life. Based on the UWI Academic tool from Assimilis.

## What it does
- Courses, timetable and rooms; deadlines and changes to them; grades and the running percentage per course.
- New lecture materials and announcements, downloaded into the student's CED folder.
- A daily briefing ("what is due this week"), a 7-day study plan, and quizzes made from the course's own slides.

## Rules (read first)
- **Read-only.** Never submit work, attempt a quiz, post, or change anything on the VLE.
- **The student's own account only**, with their permission, on their own machine.
- **Passwords:** ask the student once, keep them in the OS keychain or an encrypted file, never in chat logs or in
  the CED repo. If the VLE shows MFA, a CAPTCHA or a password-change page, stop and ask the student to do it.
- Be gentle: one sync at a time, a few seconds between pages, no more than a few syncs a day.

## Procedure
1. Ask for the VLE address (for UWI Mona: https://vle.mona.uwi.edu). Log in through the normal login page with the
   student's details, or use the student's existing browser session if your agent has a browser tool.
2. Read the course list (Moodle: the Dashboard / "My courses"), then for each course: the calendar and assignment
   pages (due dates), the grades page (percentage), resources (files) and the announcements forum.
3. Save everything as CED items in the student's own folder (`kind: course`, `deadline`, `grade`, `material`), with
   the date it was read. Keep a change log when a due date moves.
4. Brief the student: what is due, what is done, what changed, and suggest the next study block.
5. When asked, make quizzes from the downloaded materials with the `ced-study` skill.

## Tools
Any browser or HTTP tool your agent has. For public pages (course outlines, YouTube lectures, Reddit threads)
use Agent Reach (https://github.com/wearecyberrock/Agent-Reach), which is read-only by design.
