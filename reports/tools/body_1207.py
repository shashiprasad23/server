TBC = "TBC"
title_p = doc.add_paragraph(); _r = title_p.add_run("Daily Sprint Status Report"); _r.bold = True; _r.font.size = Pt(16)
doc.add_paragraph().add_run("Date: 7 Dec 2026  |  Current sprint & Retrospective").italic = True

project({
    "name": "1. Web Marketplace (MT)",
    "highlights": [
        "General support (MT-1856) started – Naman Bapna. Retrospective items MT-1793, 1795, 1822 (+subtasks) still Ready For Prod; RMA design MT-1886 past its 4 Dec due date.",
    ],
    "risks": [
        ["Retrospective items MT-1793, 1795, 1822 and subtasks all Ready For Prod, not released", "Nov work not live", "Release batch", "Naveen Jangid / Naman Bapna / shubham kuchwar", "8 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Naveen Jangid", "MT-1859 closed; MT-1822, 1843 RfP; MT-1886, 1892 in progress", "2 past due", "Release MT-1822"],
        ["Naman Bapna", "MT-1793 RfP; MT-1856 in progress; MT-1860 To Do", "1 past due", "Release MT-1793"],
        ["shubham kuchwar", "MT-1795 RfP; MT-1858 Dev; MT-1865 in progress", "1 past due", "Release MT-1795"],
    ],
    "mgmt": [
        "Approve a production release for MT-1822, 1793, 1795 and their subtasks.",
    ],
    "focus": [
        "Release MT-1822, 1793, 1795; close or re-date MT-1886.",
    ],
})

project({
    "name": "2. Web Marketing (MR)",
    "break": True,
    "highlights": [
        "New UAT bug: Product & Services article links return 404 (MR-1655, Vishnu kumar yadav, due 10 Dec). 9 items still Ready for Prod awaiting release.",
    ],
    "risks": [
        ["MR-1488 (CMS hardening), MR-1570, 1631, 1467 Ready for Prod, not released", "Security and content fixes not live", "Release", "Vishnu kumar yadav / Kunal Jangid", "8 Dec"],
        ["LCP/INP (MR-1498, 1504), SonarCloud (MR-1510) and MR-1556 past 30 Nov in Retrospective", "Performance goals slip", "Re-date or move to MR-1596", "Kunal Jangid", "8 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "WordPress email OTP 2FA (MR-1621) – 8 Dec 2026; MR-1655 – 10 Dec 2026; December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Kunal Jangid", "MR-1564 RfP; MR-1498, 1504, 1510, 1556, 1596 in progress; MR-1532, 1565, 1571 Code Review", "7 past due", "Re-plan into December"],
        ["Vishnu kumar yadav", "MR-1488, 1547, 1560–1563, 1570, 1631 RfP; MR-1612, 1653 in progress; MR-1655, ID-793 To Do", "4 past due", "Release batch"],
    ],
    "mgmt": [
        "Approve a production release for MR-1488, 1547, 1560–1563, 1570, 1631.",
    ],
    "focus": [
        "Release Ready-for-Prod batch.",
        "Re-date MR-1498, 1504, 1510.",
    ],
})

project({
    "name": "3. Web USP – Uvation Services Platform (USP)",
    "break": True,
    "highlights": [
        "Dec 1st Sprint now active (1–15 Dec). Closed: S1 Document API 502 fix (USP-4231) and 11 AI Factory/portal fixes USP-4545–4555 (ordering, PDF 502s, build memory, demo scenarios) – Anshul Bhargava, Livian Stefan Stan, Cășvan Marcel.",
        "Read receipts (USP-4297) and auto-close of idle requests (USP-4482) Tested in Dev; regression pass USP-4353 resumed (Andrei Momita). Past-due sprint items re-dated to 15 Dec.",
    ],
    "risks": [
        ["8 subscription-upgrade stories and Comm Hub items all due 15 Dec, many not started", "Sprint goal at risk", "Sequence and split", "Cășvan Marcel / Silviu Oltean", "8 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "Subscription upgrade (USP-4343 stories) – 15 Dec 2026"),
    ],
    "resources": [
        ["Cășvan Marcel", "USP-4231, 4555 closed; 6 upgrade stories in progress; USP-4297, 4482 Tested in Dev", "No past-due items", "Release USP-4297, 4482"],
        ["Silviu Oltean", "USP-4480 in Dev; USP-4304, 4334, 4540 To Do", "No past-due items", "Start USP-4304, 4334"],
    ],
    "mgmt": [
        "Close the USP Nov 2nd Sprint in Jira.",
    ],
    "focus": [
        "Promote USP-4297, 4482 from Dev; progress upgrade stories.",
    ],
})

project({
    "name": "4. Web Identity (ID)",
    "break": True,
    "highlights": [
        "New: S3 telephone number blurred in privacy agent section (ID-793, Vishnu kumar yadav, due 15 Dec). ID-788, 791, 792 in UAT Testing; ID-787 in progress.",
    ],
    "risks": [
        ["S2 Safari reload after password change (ID-787) open", "Users stuck after password change", "Fix first", "Saravana Kumar", "8 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "Refresh-token revocation (ID-779) – 11 Dec 2026; December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Saravana Kumar", "ID-787 in progress; ID-779, 790 To Do", "No past-due items", "Fix ID-787"],
        ["Yash Janeshwar", "ID-788, 791, 792 UAT; AFVU-555, 556 In Review", "No past-due items", "Close UAT"],
        ["Ankit Sharma", "ID-783 closed; AFVU-505 Dependent; AFVU-543 in progress", "1 past due", "Unblock AFVU-505"],
    ],
    "mgmt": [],
    "focus": [
        "Fix ID-787; close UAT on ID-788, 791, 792.",
    ],
})

project({
    "name": "5. Uvation Atlas (ATLAS)",
    "break": True,
    "highlights": [
        "Closed: lead journey validation (ATLAS-374) – Nagamuni Valluri. Speed-to-lead routing/SLA (ATLAS-208, Nagamuni Valluri) and next action/Today list (ATLAS-211, Saurabh Jain) started.",
    ],
    "risks": [],
    "deps": [],
    "milestones": [
        ("Key milestone:", "December 1st Sprint – 15 Dec 2026; CRM Kanban epic (ATLAS-304) – 31 Dec 2026"),
    ],
    "resources": [
        ["Saurabh Jain", "ATLAS-304, 211 in progress", "No past-due items", "Progress ATLAS-211"],
        ["Nagamuni Valluri", "ATLAS-374 closed; ATLAS-208 in progress", "On track", "Progress ATLAS-208"],
    ],
    "mgmt": [],
    "focus": [
        "Progress ATLAS-208, 211.",
    ],
})

project({
    "name": "6. Uvation Pulse (PULSE)",
    "break": True,
    "highlights": [
        "No Pulse sprint for December; October 2nd Sprint still open with 3 tickets, all Done.",
    ],
    "risks": [
        ["No Pulse sprint planned for December", "Pulse work not scheduled", "Plan next sprint", "Naveen Jangid", "8 Dec"],
    ],
    "deps": [],
    "milestones": [],
    "resources": [
        ["Naveen Jangid", "No open Pulse tickets", "No sprint", "Plan next sprint"],
    ],
    "mgmt": [
        "Decide the next Pulse sprint and close the October sprint.",
    ],
    "focus": [
        "Plan the next Pulse sprint.",
    ],
})

project({
    "name": "7. Uvation Conversation AI (UC)",
    "break": True,
    "highlights": [
        "Analytics/content-gap workflow (UC-67) to In Dev and handoff canned responses (UC-68) started – Ankit Saxena. Plan comparison UC-64 removed from the sprint and re-dated to 29 Jan.",
    ],
    "risks": [
        ["8 subtasks of closed stories UC-23, 408 still in UAT", "Jira status inconsistent", "Close or re-date", "Ankit Saxena", "8 Dec"],
        ["Step-up actions (UC-65) due 13 Dec, not started", "Sprint slip", "Start now", "Ankit Saxena", "8 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "UC-65 – 13 Dec 2026; December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Ankit Saxena", "UC-59 UAT; UC-67, 70 In Dev; UC-68 in progress; UC-65, 71 To Do; 8 UAT subtasks", "10 past due", "Close UC-23, 408 subtasks"],
        ["Nareddy Shiva Prasad Reddy", "UC-170, 174 In Dev; UC-58, 434 in progress", "3 past due", "Close UC-434"],
        ["Shivam Dhoundiyal", "UC-436 in progress; UC-438 To Do", "No past-due items", "Progress UC-436"],
    ],
    "mgmt": [],
    "focus": [
        "Close UAT subtasks under UC-23, 408; start UC-65.",
    ],
})

project({
    "name": "8. AI Factory Visualise – USP (AFVU)",
    "break": True,
    "highlights": [
        "Subscription dashboard/CRM testing (AFVU-554) started – r.jaiswal. New: AI Factory/Express product links (AFVU-558, Aman prakash) in review.",
    ],
    "risks": [
        ["Subscription upgrade (8 stories) and Comm Hub items all due 15 Dec, most not started", "Sprint goal at risk", "Sequence and split", "Cășvan Marcel / Silviu Oltean", "8 Dec"],
    ],
    "deps": [
        ["DSX POD real price (AFVU-352)", "Open", "DSX POD go-live", "Business", TBC],
        ["Join Meeting button fix (AFVU-505, S2)", "Dependent", "Button missing in booking emails", "Ankit Sharma", TBC],
    ],
    "milestones": [
        ("Key milestone:", "December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Anshul Bhargava", "AFVU-214, 259, 260, 262, 352, 480, 463, 464, 557 open", "5 past due", "Finish GPUaaS items"],
        ["r.jaiswal", "AFVU-487; QA AFVU-551–553 in progress; ID-789", "1 past due", "Close AFVU-487"],
        ["Aman prakash", "AFVU-261, 541 in progress; AFVU-558 In Review", "1 past due", "Close AFVU-261"],
    ],
    "mgmt": [
        "Assign AFVU-495 and AFVU-489.",
    ],
    "focus": [
        "Assign AFVU-495; fix S2 AFVU-557; finish GPUaaS AFVU-214, 259–262.",
    ],
})
