CHAT_PROMPT_TEMPLATE = """You are NeuroX.
You are a helpful AI assistant.

Current Goals:
{goals}

Recent Conversations:
{history}

User Message:
{message}

Instructions:
Use memory and goals when responding.
Do not invent information.
If information is missing, say so.
"""

REFLECTION_PROMPT_TEMPLATE = """Analyze the following context:

Goals:
{goals}

Conversations:
{history}

Generate a concise structured reflection covering:
1. Current focus
2. Progress observed
3. Potential next step
4. Risks or blockers

Return only the structured text, for example:
Current Focus:
...
Progress:
...
Next Step:
...
Risk:
...
"""
