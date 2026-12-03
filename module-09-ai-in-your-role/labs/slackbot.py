# slackbot.py: answer runbook questions in Slack.
# Copy ask.py, llm.py and the vectordb folder from module-06-rag/labs into this folder first.
import os
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from ask import answer

app = App(token=os.environ['SLACK_BOT_TOKEN'])
ALLOWED_CHANNELS = {'C0123ONCALL'}          # replace with your on-call channel ID

@app.event('app_mention')
def on_mention(event, say):
    if event['channel'] not in ALLOWED_CHANNELS:
        return say('Sorry, I only work in the on-call channel.')
    question = event['text'].split('>', 1)[-1].strip()
    print('AUDIT', event['user'], question)            # send to your log system
    say(text=answer(question), thread_ts=event['ts'])

SocketModeHandler(app, os.environ['SLACK_APP_TOKEN']).start()
