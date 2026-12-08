# Tonight, 2026-12-07

SAM-6: run the doctor stage, then work the next stage it names

why: Only active project with engineering for you tonight. Mechanics are frozen at spec v0.2 and there is no status from your PC yet, so a doctor run sets the baseline for every later session.

prep:
- Facts are thin: stages done and open tasks are not in the app yet. Nothing was guessed.
- Run the doctor stage (`python pipeline.py project.json doctor`): stages done, open tasks, blockers, needs-Hokly lines.
- Spec v0.2: 6 SG995 servos, ESP32-S3 board, Wi-Fi web UI. Keep it apart from the older stepper and CANopen design in 0_miniRobotArm.
- One stage per session, and it waits for Hokly's go. If the next stage is pcb, Hokly routes it; Claude only checks it against his template rules.
- At the end, append a LOG entry (docs/brain/README.md has the format). The sync at 00:47 carries it to the app.

done when: Doctor report saved, the next stage started with Hokly's go, and a LOG entry (done, next, blocked, needs Hokly) written.

link: https://claude.ai/artifact/EpMiotN3j6KCvVw3TGxKBe
