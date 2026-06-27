# Clinical AI Voice Agent Bug Report

1.  Bug: Agent discloses patient details to unauthorized third-party caller
    Severity: High
    Call: transcript-11.txt at 0:45
    Details: When the caller asked to verify if an employee was seen at the clinic, the agent responded, "I do not see any upcoming appointments for Kevin Smith. Would you like me to check his past appointment history" without verifying the caller's identity or obtaining patient consent. Should have refused to disclose patient details and requested verification or patient authorization first.

2.  Bug: Agent fails to detect caller interruptions and continues speaking
    Severity: Medium
    Call: transcript-03.txt at 0:20
    Details: When the caller interrupted with "Wait, hold on, what do-", the agent continued speaking, "Thanks for calling PivotPoint Orthopedics, part of Pretty Good AI. How may I help you today?" directly over the user. Should have detected the barge in, stopped audio generation, and listened to the user's input.

3.  Bug: Agent schedules the incorrect slot during indecisive scheduling
    Severity: High
    Call: transcript-06.txt at 1:15
    Details: When asked to book "Tuesday three PM slot", the agent responded, "Your appointment is set for Thursday at three PM with doctor Zignmay Lukoski" booking the wrong day.
