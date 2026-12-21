# Lecture 9.7: Use case: a Slack ChatOps bot

Part of [Module 09](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 9.7:** Use case: a Slack ChatOps bot

## Files

| File | What it is |
|------|------------|
| `slackbot.py` | A Slack bot that answers runbook questions with the Module 6 assistant |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-09-ai-in-your-role/09-07-slack-chatops-bot
cp slackbot.py ../../module-06-rag/06-05-runbook-assistant/
cd ../../module-06-rag/06-05-runbook-assistant
python ask.py How do I fail over Redis     # what the bot will answer
pip install slack_bolt
python slackbot.py
```

Before `python slackbot.py`: create a Slack app in a test workspace, turn on Socket Mode, add the scopes `app_mentions:read` and `chat:write`, put `SLACK_BOT_TOKEN` and `SLACK_APP_TOKEN` in your `.env`, and set `ALLOWED_CHANNELS` in `slackbot.py` to your test channel.

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
