TBC = "TBC"
title_p = doc.add_paragraph(); _r = title_p.add_run("Daily Sprint Status Report"); _r.bold = True; _r.font.size = Pt(16)
doc.add_paragraph().add_run("Date: 30 Nov 2026  |  Current sprint & Retrospective").italic = True

project({
    "name": "1. Web Marketplace (MT)",
    "highlights": [
        "No Marketplace ticket changed status today. Sales Dashboard (MT-1822) and subtasks MT-1826–1833 await release; MT-1829 passed its 27 Nov due date in Ready For Prod.",
    ],
    "risks": [
        ["MT-1823–1825 still in Dev and past due while MT-1822 is Ready For Prod; MT-1843, 1844, 1852 past due", "Dashboard release held or Jira inaccurate", "Close or re-date subtasks", "Naveen Jangid", "1 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "Sales Dashboard release (MT-1822) and Store Credit/RMA – 30 Nov 2026"),
    ],
    "resources": [
        ["Naveen Jangid", "MT-1823–1825, 1844 Dev; MT-1843, 1846, 1848, 1852, 1859 in progress", "6 past due", "Close MT-1852"],
        ["Naman Bapna", "MT-1826–1833 Ready For Prod; MT-1860 To Do", "1 past due (MT-1829)", "Release with MT-1822"],
        ["Kannan Elangovan", "MT-1851 in progress (no due date)", "Also carries MR items", "Date MT-1851"],
    ],
    "mgmt": [
        "Approve the production release of the Sales Dashboard (MT-1822).",
    ],
    "focus": [
        "Release MT-1822; close MT-1823–1825 and MT-1852.",
    ],
})

project({
    "name": "2. Web Marketing (MR)",
    "break": True,
    "highlights": [
        "New: footer API to match the updated footer design (MR-1631, Vishnu kumar yadav, Dev, due today). Vishnu kumar yadav still holds 15 past-due CMS hardening and content items.",
    ],
    "risks": [
        ["Chatbot card fix (MR-1467) Ready for Prod and async ticket fallback (MR-1476) in UAT, both past due", "Fixes not live", "Release; close UAT", "Kunal Jangid", "1 Dec"],
        ["CMS hardening MR-1489–1497 and content MR-1560–1563, 1569, 1570 past due", "Security fixes and pages delayed", "Re-date or close", "Vishnu kumar yadav", "1 Dec"],
        ["Production issues (MR-1547) have no due date", "Live-site defects untracked by date", "Set a due date", "Vishnu kumar yadav", "1 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "Nov 2nd Sprint stories – 30 Nov 2026"),
    ],
    "resources": [
        ["Kunal Jangid", "MR-1467 Ready for Prod; MR-1476 UAT; MR-1362 Code Review; MR-1557 Code Review; MR-1510, 1564, 1565, 1571 active", "3 past due", "Release MR-1467"],
        ["Vishnu kumar yadav", "MR-1489–1497 Dev; MR-1569; MR-1560–1563, 1570 Code Review", "15 past due", "Re-date MR-1489–1497"],
    ],
    "mgmt": [],
    "focus": [
        "Release MR-1467; close MR-1476 UAT.",
        "Close Code Review on MR-1560–1563, 1570.",
    ],
})

project({
    "name": "3. Web USP – Uvation Services Platform (USP)",
    "break": True,
    "highlights": [
        "Hub notifications – portal bell and email (USP-4302) and ACS chat events webhook (USP-4441) Tested in Dev – Silviu Oltean. Nov 2nd Sprint still not started.",
    ],
    "risks": [
        ["S1 Document API 502 (USP-4231) still To Do in the unstarted Nov 2nd Sprint", "Document flows fail in production", "Start sprint; fix first", "Cășvan Marcel", "1 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "Regression pass (USP-4353) and Nov 2nd Sprint incl. carry-overs – 30 Nov 2026"),
    ],
    "resources": [
        ["Silviu Oltean", "USP-4302, 4441 Tested in Dev; USP-4483 in Dev", "No past-due items", "Release USP-4302, 4441"],
        ["Livian Stefan Stan", "USP-4464 in progress; USP-4467 next", "No past-due items", "Progress USP-4464"],
        ["Cășvan Marcel", "USP-4471, 4472 Tested in Dev; USP-4299 in Dev; USP-3985 in progress; USP-4231 (S1) To Do", "S1 not started", "Start USP-4231"],
    ],
    "mgmt": [
        "Start the USP Nov 2nd Sprint and close the Nov 1st Sprint in Jira.",
    ],
    "focus": [
        "Start S1 fix USP-4231.",
        "Complete server sync USP-4512.",
    ],
})

project({
    "name": "4. Web Identity (ID)",
    "break": True,
    "highlights": [
        "Closed: B2C policy deployment and Rafay SSO production config (ID-780) and meeting recap/lobby permissions (ID-786) – Saravana Kumar; SendGrid template and reset link (ID-784) – Yash Janeshwar. ID-781, 782 to UAT Testing (r.jaiswal).",
    ],
    "risks": [],
    "deps": [],
    "milestones": [
        ("Key milestone:", "ID-779, 781–783 – 30 Nov 2026 (today)"),
    ],
    "resources": [
        ["Saravana Kumar", "ID-780, 786 closed; ID-783 in progress; ID-779 To Do", "No past-due items", "Close ID-783"],
        ["Yash Janeshwar", "ID-784 closed; AFVU-497, 498 in progress; AFVU-505 Dependent", "AFVU-505 blocked", "Name the AFVU-505 blocker"],
    ],
    "mgmt": [],
    "focus": [
        "Close UAT on ID-781, 782; close ID-783; plan ID-779.",
    ],
})

project({
    "name": "5. Uvation Atlas (ATLAS)",
    "break": True,
    "highlights": [
        "Closed: Playwright/analytics work (ATLAS-297) and lead pass flow (ATLAS-360) – Nagamuni Valluri; pilot enablement (ATLAS-354) – Saurabh Jain. Only the CRM Kanban epic (ATLAS-304, due 31 Dec) remains open.",
    ],
    "risks": [
        ["ATLAS-304 now due 31 Dec, beyond the sprint end (30 Nov)", "Epic spans next sprint", "Split into sprint-sized stories", "Saurabh Jain", "1 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "CRM Kanban epic (ATLAS-304) – 31 Dec 2026"),
    ],
    "resources": [
        ["Saurabh Jain", "ATLAS-354 closed; ATLAS-304 in progress", "No past-due items", "Split ATLAS-304"],
        ["Nagamuni Valluri", "ATLAS-297, 360 closed", "No open Atlas items", "Assign December sprint work"],
    ],
    "mgmt": [
        "Confirm the ATLAS-304 re-date to 31 Dec.",
    ],
    "focus": [
        "Plan the December sprint; split ATLAS-304 into sprint stories.",
    ],
})

project({
    "name": "6. Uvation Pulse (PULSE)",
    "break": True,
    "highlights": [
        "No November Pulse sprint in Jira. October 2nd Sprint (still open): 3 tickets – 3 Done.",
    ],
    "risks": [
        ["No Pulse sprint planned for November", "Pulse work not scheduled", "Plan next sprint", "Naveen Jangid", "1 Dec"],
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
        "Teams handoff agent experience (UC-70, Ankit Saxena) and compliance-first gate (UC-174, Nareddy Shiva Prasad Reddy) moved to In Dev. 18 Retrospective subtasks still in UAT past due.",
    ],
    "risks": [
        ["8 subtasks of closed stories UC-23, 408 still in UAT and past due", "Jira status inconsistent", "Close or re-date subtasks", "Ankit Saxena", "1 Dec"],
        ["10 dashboard/Comm Hub subtasks in UAT past due; UC-68 not started", "UAT backlog", "Close UAT; re-plan UC-68", "Shivam Dhoundiyal / Ankit Saxena", "1 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "Nov 2nd Sprint stories – 30 Nov 2026"),
    ],
    "resources": [
        ["Ankit Saxena", "UC-59 UAT; UC-70 in progress; UC-68 To Do; 8 UAT subtasks", "9 past due", "Close UC-23, 408 subtasks"],
        ["Shivam Dhoundiyal", "UC-423 UAT; UC-428 in progress; 10 subtasks UAT; USP-4512", "11 past due", "Close UAT"],
        ["Nareddy Shiva Prasad Reddy", "UC-170, 174 In Dev", "No past-due items", "Progress UC-170"],
    ],
    "mgmt": [],
    "focus": [
        "Close UAT subtasks under UC-23 and UC-408.",
        "Close dashboard (UC-403–422) and Comm Hub (UC-424–427) UAT.",
    ],
})

project({
    "name": "8. AI Factory Visualise – USP (AFVU)",
    "break": True,
    "highlights": [
        "Meeting email fixes AFVU-497, 498 back to In Progress (Yash Janeshwar); AFVU-505 still Dependent. Nov 2nd Sprint ended 29 Nov; AFVU-495 unassigned, past due since 23 Nov.",
    ],
    "risks": [
        ["GPUaaS AFVU-214, 259–262 and DSX POD price (AFVU-352) past due", "GPUaaS release not ready", "Finish before switch-on (AFVU-480)", "Anshul Bhargava", "1 Dec"],
        ["AFVU-495 (past due) and AFVU-489 unassigned", "Release prep and bug unowned", "Assign both", "Anshul Bhargava", "1 Dec"],
    ],
    "deps": [
        ["DSX POD real price (AFVU-352)", "Open", "DSX POD go-live", "Business", TBC],
        ["Join Meeting button fix (AFVU-505, S2)", "Dependent", "Button missing in booking emails", "Yash Janeshwar", TBC],
    ],
    "milestones": [],
    "resources": [
        ["Anshul Bhargava", "AFVU-480 started; AFVU-214, 259, 260, 262, 352 open", "5 past due", "Finish GPUaaS items"],
        ["Aman prakash", "AFVU-490 closed; AFVU-261 in progress", "1 past due", "Close AFVU-261"],
    ],
    "mgmt": [
        "Assign AFVU-495 and AFVU-489; close the Nov 2nd Sprint (ended 29 Nov) and plan the next.",
    ],
    "focus": [
        "Assign and start production DB set-up (AFVU-495).",
        "Finish GPUaaS hardening (AFVU-214) and AFVU-259–262.",
    ],
})
