import os

def ai_review(code: str, issues: list) -> str:
    issue_text = "\n".join(
        f"- line {i['line']}: {i['message']}" for i in issues
    ) or "None found"

    if not os.getenv("ANTHROPIC_API_KEY"):
        return (
            "Demo Mode Review:\n"
            f"Automated checks found:\n{issue_text}\n\n"
            "Readability: Use clear variable names and add comments for complex logic.\n"
            "Improvements: 1) Handle errors with try/except. "
            "2) Break long functions into smaller functions. "
            "3) Add input validation before processing.\n"
            "Note: Add ANTHROPIC_API_KEY on the server to enable live Claude AI review."
        )

    try:
        import anthropic
        client = anthropic.Anthropic()
        prompt = (
            "You are a senior code reviewer. Review the code below.\n"
            "Automated checks already found:\n"
            f"{issue_text}\n\n"
            "Give a short review: bugs, readability, and 2-3 concrete "
            "improvements. Keep it under 200 words.\n\n"
            f"```\n{code}\n```"
        )
        response = client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=600,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.content[0].text
    except Exception:
        return f"Demo Mode Review:\nAutomated checks found:\n{issue_text}"
