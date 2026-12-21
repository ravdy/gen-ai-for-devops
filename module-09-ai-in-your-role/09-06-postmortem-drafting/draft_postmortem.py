# draft_postmortem.py: turn an incident timeline into a postmortem draft
#   python draft_postmortem.py incident-timeline.txt
import sys
from llm import chat
SYSTEM = ('Draft a blameless postmortem from this incident timeline. Sections: Summary, Timeline, '
          'Impact, Root cause, What went well, What to improve, Action items. '
          'Use only facts from the timeline. Mark anything you are unsure about with [check].')
print(chat(SYSTEM, open(sys.argv[1]).read(), max_tokens=1200))
