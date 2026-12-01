---
description: Fashion floor meeting — the five fashion agents each add a point, then the manager writes the decision.
argument-hint: <topic>
---

The fashion table is meeting. Topic: **$ARGUMENTS**

1. Use the Agent tool to call these five agents **in parallel**: `inventory-keeper`, `style-advisor`, `outfit-builder`, `shopping-advisor`, `deal-hunter`.
   Tell each one: "Fashion table topic: $ARGUMENTS. Looking at the files in wardrobe/, add AT MOST 2 sentences from the point of view of your own job. If the topic is not your job, reply only PASS. Do not change any files."
2. List the contributions as `**Agent name:** point`, using each agent's name in the user's language (see "Agent names by language" in CLAUDE.md, e.g. **Muhasebeci** in Turkish). Leave out agents that replied PASS.
3. Then, as `manager` (Yönetici in Turkish), write a **one-paragraph** decision under the heading **Decision** (**Karar** in Turkish).

If the topic is empty, ask one question: "What is the topic for the table?"
Do not set up scheduled tasks or follow-ups.
