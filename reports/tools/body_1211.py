TBC = "TBC"
title_p = doc.add_paragraph(); _r = title_p.add_run("Daily Sprint Status Report"); _r.bold = True; _r.font.size = Pt(16)
doc.add_paragraph().add_run("Date: 11 Dec 2026  |  Current sprint & Retrospective").italic = True

project({
    "name": "1. Web Marketplace (MT)",
    "highlights": [
        "No Marketplace ticket changed status today. RMA flow design (MT-1886) still past its 4 Dec due date.",
    ],
    "risks": [
        ["RMA flow design (MT-1886) past its 4 Dec due date", "RMA rebuild sequencing", "Close or re-date", "Naveen Jangid", "12 Dec"],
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
        "Closed: marketplace footer link fix (MR-1662) – Vishnu kumar yadav. Retest issues on MR-1560–1563 (MR-1633) being fixed – Kunal Jangid.",
        "New: FAQ schema blank entries (MR-1667, Dev), Kemi content (MR-1668), production sitemap 404 event URLs (MR-1669). Case study content (MR-1658) passed its 10 Dec due date.",
    ],
    "risks": [
        ["Content updates MR-1560–1564 Ready for Prod but retest found issues (MR-1633)", "Pages not live", "Fix MR-1633, then release", "Vishnu kumar yadav / Kunal Jangid", "12 Dec"],
        ["CMS videos (MR-1653) and case studies (MR-1658) past due", "Content slip", "Close or re-date", "Vishnu kumar yadav", "12 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "MR-1667, 1668 – 11 Dec 2026 (today); December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Kunal Jangid", "MR-1564 RfP; MR-1557 UAT; MR-1596, 1633 in progress", "2 past due", "Release MR-1564"],
        ["Vishnu kumar yadav", "MR-1662 closed; MR-1560–1563 RfP; MR-1653, 1658, 1667 in progress; MR-1668, 1669, ID-798 To Do", "6 past due", "Close MR-1653, 1658"],
    ],
    "mgmt": [
        "Approve release of MR-1560–1564 once MR-1633 retest issues are fixed.",
    ],
    "focus": [
        "Close MR-1633 retest issues; close MR-1653, 1658, 1667, 1668.",
    ],
})

project({
    "name": "3. Web USP – Uvation Services Platform (USP)",
    "break": True,
    "highlights": [
        "Teams activity-feed notifications for engineers (USP-4304) started – Silviu Oltean.",
    ],
    "risks": [
        ["8 subscription-upgrade stories and Comm Hub items all due 15 Dec, many not started", "Sprint goal at risk", "Sequence and split", "Cășvan Marcel / Silviu Oltean", "12 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "Subscription upgrade (USP-4343 stories) – 15 Dec 2026"),
    ],
    "resources": [
        ["Cășvan Marcel", "USP-4231, 4555 closed; 6 upgrade stories in progress; USP-4297, 4482 Tested in Dev", "No past-due items", "Release USP-4297, 4482"],
        ["Silviu Oltean", "USP-4478, 4480, 4557 Tested in Dev; USP-4304 in progress; USP-4334, 4540 To Do", "No past-due items", "Start USP-4304, 4334"],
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
        "Closed: site-capacity notification types (ID-788), meeting notification backend (ID-791, 792) and Node.js/Django upgrades (ID-795, 796) – Yash Janeshwar. ID-789 Ready for Prod (Saravana Kumar); ID-790 in UAT (r.jaiswal).",
        "New: S2 'add profile to list' API returns 400 in Identity production (ID-798, Vishnu kumar yadav, due 15 Dec).",
    ],
    "risks": [
        ["S2 production API 400 (ID-798) and company logo (ID-797) not started", "Customer-facing defects", "Start fixes", "Vishnu kumar yadav / Yash Janeshwar", "12 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "Refresh-token revocation (ID-779) – 11 Dec 2026; December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Saravana Kumar", "ID-789 RfP; ID-787 UAT Testing; ID-779 in progress", "No past-due items", "Close ID-787 UAT"],
        ["Yash Janeshwar", "ID-788, 791, 792, 795, 796 closed; ID-797 To Do; AFVU-505", "No past-due items", "Start S2 ID-797"],
        ["Ankit Sharma", "AFVU-543 in progress", "No past-due items", "Progress AFVU-543"],
    ],
    "mgmt": [],
    "focus": [
        "Start S2 fixes ID-797, 798; release ID-789; close UAT on ID-787, 790.",
    ],
})

project({
    "name": "5. Uvation Atlas (ATLAS)",
    "break": True,
    "highlights": [
        "Closed: activity-based next action and Today list (ATLAS-211) – Saurabh Jain. ATLAS-208, 304 in progress.",
    ],
    "risks": [],
    "deps": [],
    "milestones": [
        ("Key milestone:", "December 1st Sprint – 15 Dec 2026; CRM Kanban epic (ATLAS-304) – 31 Dec 2026"),
    ],
    "resources": [
        ["Saurabh Jain", "ATLAS-211 closed; ATLAS-304 in progress", "No past-due items", "Split ATLAS-304"],
        ["Nagamuni Valluri", "ATLAS-374 closed; ATLAS-208 in progress", "On track", "Progress ATLAS-208"],
    ],
    "mgmt": [],
    "focus": [
        "Progress ATLAS-208; split ATLAS-304.",
    ],
})

project({
    "name": "6. Uvation Pulse (PULSE)",
    "break": True,
    "highlights": [
        "No Pulse sprint for December; October 2nd Sprint still open with 3 tickets, all Done.",
    ],
    "risks": [
        ["No Pulse sprint planned for December", "Pulse work not scheduled", "Plan next sprint", "Naveen Jangid", "12 Dec"],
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
        "Handoff canned responses (UC-68) moved to In Dev – Ankit Saxena; customer agents UI/API/RBAC (UC-438) started – Shivam Dhoundiyal.",
    ],
    "risks": [
        ["8 subtasks of closed stories UC-23, 408 still in UAT", "Jira status inconsistent", "Close or re-date", "Ankit Saxena", "12 Dec"],
        ["Step-up actions (UC-65) due 13 Dec, not started", "Sprint slip", "Start now", "Ankit Saxena", "12 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "UC-65 – 13 Dec 2026; December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Ankit Saxena", "UC-67, 68 In Dev; UC-71 in progress; UC-65 To Do; 8 UAT subtasks", "8 past due", "Close UC-23, 408 subtasks"],
        ["Nareddy Shiva Prasad Reddy", "UC-170, 174, 434 closed; UC-58 in progress", "No past-due items", "Progress UC-58"],
        ["Shivam Dhoundiyal", "UC-436 In Dev; UC-438 in progress", "No past-due items", "Progress UC-436"],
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
        "Closed: site capacity backend and frontend (AFVU-555, 556) – Yash Janeshwar. S2 Join Meeting button fix (AFVU-505) now with Yash Janeshwar, in progress.",
    ],
    "risks": [
        ["GPUaaS AFVU-214, 259, 260 and AFVU-352 past due", "GPUaaS release not ready", "Finish before switch-on (AFVU-480)", "Anshul Bhargava", "12 Dec"],
        ["S2 bugs AFVU-557, 561 open", "Customer-facing defects", "Fix first", "Anshul Bhargava", "12 Dec"],
        ["AFVU-495, 489 unassigned", "Release prep and bug unowned", "Assign both", "Anshul Bhargava", "12 Dec"],
    ],
    "deps": [
        ["DSX POD real price (AFVU-352)", "Open", "DSX POD go-live", "Business", TBC],
    ],
    "milestones": [
        ("Key milestone:", "December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Anshul Bhargava", "AFVU-262 closed; AFVU-214, 259, 260, 352, 480, 463, 464, 557, 561 open", "4 past due", "Finish GPUaaS items"],
        ["Yash Janeshwar", "AFVU-555, 556 closed; AFVU-505 in progress", "1 past due", "Close AFVU-505"],
        ["Aman prakash", "AFVU-261 closed; AFVU-541 in progress; AFVU-558 In Review", "No past-due items", "Close AFVU-558"],
    ],
    "mgmt": [
        "Assign AFVU-495 and AFVU-489.",
    ],
    "focus": [
        "Assign AFVU-495; fix S2 AFVU-557, 561; finish GPUaaS AFVU-214.",
    ],
})
