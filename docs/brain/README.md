# Brain bridge

This folder connects this project to Hokly's Personal Automation app.

- `TONIGHT.md`: tonight's engineering plan. The brain writes it around 20:47 (Paris time) on weekdays.
- `INBOX.md`: tasks Hokly approved in the app. Agents only change an item's `status:` line.
- `LOG.md`: one entry per work session, newest at the bottom. Written by the agent at the end of a session.

LOG entry format (8 lines at most):

    ## YYYY-MM-DD HH:MM (agent name)
    done: what changed, with file names
    next: the next concrete step
    blocked: what is blocked, or none
    needs Hokly: a decision or action only he can take, or none
