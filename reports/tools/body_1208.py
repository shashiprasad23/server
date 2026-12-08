TBC = "TBC"
title_p = doc.add_paragraph(); _r = title_p.add_run("Daily Sprint Status Report"); _r.bold = True; _r.font.size = Pt(16)
doc.add_paragraph().add_run("Date: 8 Dec 2026  |  Current sprint & Retrospective").italic = True

project({
    "name": "1. Web Marketplace (MT)",
    "highlights": [
        "Retrospective cleared – closed: Sales Dashboard MT-1822 with subtasks MT-1823–1833, General MT-1793/1794, Store Credit/RMA MT-1795 and MT-1843. RMA photo-evidence fix MT-1858 closed (shubham kuchwar).",
    ],
    "risks": [
        ["RMA flow design (MT-1886) past its 4 Dec due date", "RMA rebuild sequencing", "Close or re-date", "Naveen Jangid", "9 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Naveen Jangid", "MT-1822, 1843 closed; MT-1886, 1892 in progress", "1 past due", "Close MT-1886"],
        ["Naman Bapna", "MT-1793, 1826–1833 closed; MT-1856 in progress; MT-1860 To Do", "No past-due items", "Date MT-1860"],
        ["shubham kuchwar", "MT-1795, 1858 closed; MT-1865 in progress", "No past-due items", "Progress MT-1865"],
    ],
    "mgmt": [],
    "focus": [
        "Close MT-1886; progress Amasty RFQ in-house (MT-1865).",
    ],
})

project({
    "name": "2. Web Marketing (MR)",
    "break": True,
    "highlights": [
        "Functional smoke regression testing (MR-1277) started – Kannan Elangovan. 9 items still Ready for Prod awaiting release; email OTP 2FA (MR-1621) due today, To Do.",
    ],
    "risks": [
        ["MR-1488 (CMS hardening), MR-1570, 1631, 1467 Ready for Prod, not released", "Security and content fixes not live", "Release", "Vishnu kumar yadav / Kunal Jangid", "9 Dec"],
        ["LCP/INP (MR-1498, 1504), SonarCloud (MR-1510) and MR-1556 past 30 Nov in Retrospective", "Performance goals slip", "Re-date or move to MR-1596", "Kunal Jangid", "9 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "WordPress email OTP 2FA (MR-1621) – 8 Dec 2026 (today); MR-1655 – 10 Dec 2026; December 1st Sprint – 15 Dec 2026"),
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
        "Engineer photos/profile cards in request chat (USP-4478) Deployed in Dev; add Sales staff to groups (USP-4480) Tested in Dev; Book a Meeting always on (USP-4557) started – Silviu Oltean.",
    ],
    "risks": [
        ["8 subscription-upgrade stories and Comm Hub items all due 15 Dec, many not started", "Sprint goal at risk", "Sequence and split", "Cășvan Marcel / Silviu Oltean", "9 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "Subscription upgrade (USP-4343 stories) – 15 Dec 2026"),
    ],
    "resources": [
        ["Cășvan Marcel", "USP-4231, 4555 closed; 6 upgrade stories in progress; USP-4297, 4482 Tested in Dev", "No past-due items", "Release USP-4297, 4482"],
        ["Silviu Oltean", "USP-4480 Tested in Dev; USP-4478 in Dev; USP-4557 in progress; USP-4304, 4334, 4540 To Do", "No past-due items", "Start USP-4304, 4334"],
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
        "Signup T&C/Privacy endpoints (ID-789) moved to UAT (r.jaiswal); B2C loader alignment (ID-790) started (Saravana Kumar).",
    ],
    "risks": [
        ["S2 Safari reload after password change (ID-787) open", "Users stuck after password change", "Fix first", "Saravana Kumar", "9 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "Refresh-token revocation (ID-779) – 11 Dec 2026; December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Saravana Kumar", "ID-787, 790 in progress; ID-779 To Do", "No past-due items", "Fix ID-787"],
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
        "No Atlas ticket changed status today. ATLAS-208, 211, 304 in progress.",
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
        ["No Pulse sprint planned for December", "Pulse work not scheduled", "Plan next sprint", "Naveen Jangid", "9 Dec"],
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
        "No Conversation AI ticket changed status today. 13 Retrospective items still past due (UC-59, 70, 170, 174, 434 and 8 UAT subtasks).",
    ],
    "risks": [
        ["8 subtasks of closed stories UC-23, 408 still in UAT", "Jira status inconsistent", "Close or re-date", "Ankit Saxena", "9 Dec"],
        ["Step-up actions (UC-65) due 13 Dec, not started", "Sprint slip", "Start now", "Ankit Saxena", "9 Dec"],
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
        "No AFVU ticket changed status today. AFVU-495 still unassigned, past due since 23 Nov; S2 PDF image bug AFVU-557 To Do.",
    ],
    "risks": [
        ["Subscription upgrade (8 stories) and Comm Hub items all due 15 Dec, most not started", "Sprint goal at risk", "Sequence and split", "Cășvan Marcel / Silviu Oltean", "9 Dec"],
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
