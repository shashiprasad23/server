TBC = "TBC"
title_p = doc.add_paragraph(); _r = title_p.add_run("Daily Sprint Status Report"); _r.bold = True; _r.font.size = Pt(16)
doc.add_paragraph().add_run("Date: 9 Dec 2026  |  Current sprint & Retrospective").italic = True

project({
    "name": "1. Web Marketplace (MT)",
    "highlights": [
        "No Marketplace ticket changed status today. RMA flow design (MT-1886) still past its 4 Dec due date.",
    ],
    "risks": [
        ["RMA flow design (MT-1886) past its 4 Dec due date", "RMA rebuild sequencing", "Close or re-date", "Naveen Jangid", "10 Dec"],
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
        "Closed: CMS API hardening MR-1488 with subtasks MR-1489–1497, footer API (MR-1631), production issues (MR-1547), chatbot card fix (MR-1467) and MR-1516.",
        "Moved to In Prod1: MR-1532, 1565, 1570, 1571, 1655. New: case study content (MR-1658, due 10 Dec). Email OTP 2FA (MR-1621) passed its 8 Dec due date.",
    ],
    "risks": [
        ["Content updates MR-1560–1564 still Ready for Prod, past due", "Pages not live", "Release", "Vishnu kumar yadav / Kunal Jangid", "10 Dec"],
        ["Email OTP 2FA (MR-1621) and CMS videos (MR-1653) past due", "Security and content slip", "Close or re-date", "Vishnu kumar yadav", "10 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "Case study content (MR-1658) – 10 Dec 2026; December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Kunal Jangid", "MR-1467 closed; MR-1532, 1565, 1571 In Prod1; MR-1564 RfP; MR-1557 UAT; MR-1596 in progress", "2 past due", "Release MR-1564"],
        ["Vishnu kumar yadav", "MR-1488–1497, 1547, 1631 closed; MR-1560–1563 RfP; MR-1621, 1653, 1658 in progress", "6 past due", "Close MR-1621"],
    ],
    "mgmt": [
        "Approve a production release for MR-1560–1564.",
    ],
    "focus": [
        "Release MR-1560–1564; close MR-1621, 1653.",
    ],
})

project({
    "name": "3. Web USP – Uvation Services Platform (USP)",
    "break": True,
    "highlights": [
        "Engineer photos/profile cards in request chat (USP-4478) Tested in Dev – Silviu Oltean.",
    ],
    "risks": [
        ["8 subscription-upgrade stories and Comm Hub items all due 15 Dec, many not started", "Sprint goal at risk", "Sequence and split", "Cășvan Marcel / Silviu Oltean", "10 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "Subscription upgrade (USP-4343 stories) – 15 Dec 2026"),
    ],
    "resources": [
        ["Cășvan Marcel", "USP-4231, 4555 closed; 6 upgrade stories in progress; USP-4297, 4482 Tested in Dev", "No past-due items", "Release USP-4297, 4482"],
        ["Silviu Oltean", "USP-4478, 4480 Tested in Dev; USP-4557 in progress; USP-4304, 4334, 4540 To Do", "No past-due items", "Start USP-4304, 4334"],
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
        "Refresh-token revocation (ID-779) started (Saravana Kumar); loader alignment (ID-790) to Dev Testing (r.jaiswal); Node.js/Django dependency upgrades ID-795, 796 started (Yash Janeshwar).",
        "New: S2 company logo not updating in Identity (ID-797, Yash Janeshwar, due 21 Dec).",
    ],
    "risks": [
        ["S2 Safari reload after password change (ID-787) open", "Users stuck after password change", "Fix first", "Saravana Kumar", "10 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "Refresh-token revocation (ID-779) – 11 Dec 2026; December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Saravana Kumar", "ID-779, 787 in progress", "No past-due items", "Fix ID-787"],
        ["Yash Janeshwar", "ID-788, 791, 792 UAT; ID-795, 796 in progress; ID-797 To Do; AFVU-497, 498 closed", "No past-due items", "Start S2 ID-797"],
        ["Ankit Sharma", "AFVU-505 Dependent; AFVU-543 in progress", "1 past due", "Unblock AFVU-505"],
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
        ["No Pulse sprint planned for December", "Pulse work not scheduled", "Plan next sprint", "Naveen Jangid", "10 Dec"],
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
        "Closed Retrospective carry-overs: RFQ-intent prompt (UC-59), Teams handoff agent experience (UC-70) – Ankit Saxena; tool-registry gateway (UC-170), compliance gate (UC-174), duplicate thank-you fix (UC-434) – Nareddy Shiva Prasad Reddy.",
    ],
    "risks": [
        ["8 subtasks of closed stories UC-23, 408 still in UAT", "Jira status inconsistent", "Close or re-date", "Ankit Saxena", "10 Dec"],
        ["Step-up actions (UC-65) due 13 Dec, not started", "Sprint slip", "Start now", "Ankit Saxena", "10 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "UC-65 – 13 Dec 2026; December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Ankit Saxena", "UC-59, 70 closed; UC-67 In Dev; UC-68 in progress; UC-65, 71 To Do; 8 UAT subtasks", "8 past due", "Close UC-23, 408 subtasks"],
        ["Nareddy Shiva Prasad Reddy", "UC-170, 174, 434 closed; UC-58 in progress", "No past-due items", "Progress UC-58"],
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
        "Closed: AFVU-261 (Aman prakash), AFVU-487 (r.jaiswal), meeting email fixes AFVU-497, 498 (Yash Janeshwar). New S2: no meeting time slots (AFVU-561, Anshul Bhargava).",
    ],
    "risks": [
        ["GPUaaS AFVU-214, 259–262 and AFVU-352 past due", "GPUaaS release not ready", "Finish before switch-on (AFVU-480)", "Anshul Bhargava", "10 Dec"],
        ["S2 bugs AFVU-557, 561 open", "Customer-facing defects", "Fix first", "Anshul Bhargava", "10 Dec"],
        ["AFVU-495, 489 unassigned", "Release prep and bug unowned", "Assign both", "Anshul Bhargava", "10 Dec"],
    ],
    "deps": [
        ["DSX POD real price (AFVU-352)", "Open", "DSX POD go-live", "Business", TBC],
        ["Join Meeting button fix (AFVU-505, S2)", "Dependent", "Button missing in booking emails", "Ankit Sharma", TBC],
    ],
    "milestones": [
        ("Key milestone:", "December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Anshul Bhargava", "AFVU-214, 259, 260, 262, 352, 480, 463, 464, 557, 561 open", "5 past due", "Finish GPUaaS items"],
        ["r.jaiswal", "AFVU-487 closed; QA AFVU-551–554 in progress; ID-789 UAT; ID-790", "No past-due items", "Close QA AFVU-551"],
        ["Aman prakash", "AFVU-261 closed; AFVU-541 in progress; AFVU-558 In Review", "No past-due items", "Close AFVU-558"],
    ],
    "mgmt": [
        "Assign AFVU-495 and AFVU-489.",
    ],
    "focus": [
        "Assign AFVU-495; fix S2 AFVU-557, 561; finish GPUaaS AFVU-214.",
    ],
})
