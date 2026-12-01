TBC = "TBC"
title_p = doc.add_paragraph(); _r = title_p.add_run("Daily Sprint Status Report"); _r.bold = True; _r.font.size = Pt(16)
doc.add_paragraph().add_run("Date: 1 Dec 2026  |  Current sprint & Retrospective").italic = True

project({
    "name": "1. Web Marketplace (MT)",
    "highlights": [
        "No Marketplace ticket changed status today. Nov 2nd Sprint (16–29 Nov) is still active in Jira with no December sprint; its open items passed their 30 Nov due date.",
    ],
    "risks": [
        ["Sales Dashboard (MT-1822) Ready For Prod but not released; Store Credit/RMA (MT-1795) and General support (MT-1793) open past 30 Nov", "Sprint goals not closed", "Release MT-1822; re-plan MT-1795", "Naveen Jangid / shubham kuchwar", "2 Dec"],
        ["Production issues MT-1852 past due since 23 Nov", "Live-site gaps remain", "Close or re-date", "Naveen Jangid", "2 Dec"],
    ],
    "deps": [],
    "milestones": [],
    "resources": [
        ["Naveen Jangid", "MT-1822 Ready For Prod; MT-1823–1825 Dev; MT-1846, 1848, 1852, 1859 in progress", "4 past due (excl. subtasks)", "Close MT-1852"],
        ["Naman Bapna", "MT-1826–1833 Ready For Prod; MT-1793 in progress; MT-1860 To Do", "1 past due", "Close MT-1793"],
        ["shubham kuchwar", "MT-1795 Store Credit/RMA in progress", "1 past due", "Re-date MT-1795"],
    ],
    "mgmt": [
        "Close the Nov 2nd Sprint, start the December sprint and approve the Sales Dashboard (MT-1822) release.",
    ],
    "focus": [
        "Release MT-1822; re-plan MT-1795, 1852 into the December sprint.",
    ],
})

project({
    "name": "2. Web Marketing (MR)",
    "break": True,
    "highlights": [
        "CMS API hardening (MR-1488) and all subtasks MR-1489–1497, plus footer API (MR-1631), moved to Ready for Prod – Vishnu kumar yadav.",
        "Content updates MR-1560–1563 and MR-1570 moved to UAT Testing, now with Kannan Elangovan; MR-1571 to Dev Testing (Kunal Jangid).",
    ],
    "risks": [
        ["Kunal Jangid holds 9 past-due items incl. LCP/INP (MR-1498, 1504), SonarCloud (MR-1510) and design story MR-1556", "Performance and design goals slip", "Re-plan into December sprint", "Kunal Jangid", "2 Dec"],
        ["CMS hardening (MR-1488) and MR-1467 Ready for Prod, not released", "Security fixes not live", "Release", "Vishnu kumar yadav / Kunal Jangid", "2 Dec"],
    ],
    "deps": [],
    "milestones": [],
    "resources": [
        ["Vishnu kumar yadav", "MR-1488 (+9 subtasks), MR-1631 Ready for Prod; MR-1569 in progress", "2 past due", "Release MR-1488"],
        ["Kunal Jangid", "MR-1467 RfP; MR-1476 UAT; MR-1362 Code Review; MR-1498, 1504, 1510, 1556, 1565, 1571 open", "9 past due", "Re-plan backlog"],
        ["Kannan Elangovan", "MR-1560–1563, 1570 UAT Testing; MR-1564 Dev Testing", "1 past due (+subtasks)", "Close UAT"],
    ],
    "mgmt": [
        "Close the Nov 2nd Sprint and approve the CMS hardening (MR-1488) release.",
    ],
    "focus": [
        "Release MR-1488, MR-1631, MR-1467.",
        "Close UAT on MR-1560–1563, 1570.",
    ],
})

project({
    "name": "3. Web USP – Uvation Services Platform (USP)",
    "break": True,
    "highlights": [
        "No USP ticket moved to Done today. Nov 2nd Sprint (16–30 Nov) is active and ended yesterday; 13 items passed their 30 Nov due date, incl. hub notifications (USP-4302) and chat webhook (USP-4441) Tested in Dev.",
    ],
    "risks": [
        ["S1 Document API 502 (USP-4231) still To Do", "Document flows fail in production", "Start first in next sprint", "Cășvan Marcel", "2 Dec"],
        ["Comm Hub items (USP-4299, 4302, 4441, 4470, 4483) only in Dev; regression pass USP-4353 open", "Hub release not ready", "Promote and test", "Silviu Oltean / Andrei Momita", "2 Dec"],
    ],
    "deps": [],
    "milestones": [],
    "resources": [
        ["Silviu Oltean", "USP-4302, 4441 Tested in Dev; USP-4483 in Dev; USP-4470 in progress", "4 past due", "Promote USP-4302, 4441"],
        ["Cășvan Marcel", "USP-4299 in Dev; USP-3985 in progress; USP-4231 (S1) To Do", "2 past due", "Start USP-4231"],
        ["Livian Stefan Stan", "USP-4464 in progress; USP-4467 To Do", "2 past due", "Re-date"],
        ["Andrei Momita", "USP-4353 regression pass in progress", "1 past due", "Close USP-4353"],
    ],
    "mgmt": [
        "Close the Nov 2nd Sprint and plan December with the S1 USP-4231 first.",
    ],
    "focus": [
        "Start USP-4231; promote Comm Hub items out of Dev.",
    ],
})

project({
    "name": "4. Web Identity (ID)",
    "break": True,
    "highlights": [
        "No Identity ticket changed status today. ID-781, 782 in UAT Testing (now Saravana Kumar) and ID-783 in progress (now Ankit Sharma) passed their 30 Nov due date.",
    ],
    "risks": [],
    "deps": [],
    "milestones": [],
    "resources": [
        ["Saravana Kumar", "ID-781, 782 UAT Testing; ID-779 To Do", "2 past due", "Close UAT"],
        ["Ankit Sharma", "ID-783 in progress; AFVU-505 Dependent", "2 past due", "Close ID-783"],
    ],
    "mgmt": [
        "Close the Nov 2nd Sprint and plan December.",
    ],
    "focus": [
        "Close UAT on ID-781, 782; close ID-783.",
    ],
})

project({
    "name": "5. Uvation Atlas (ATLAS)",
    "break": True,
    "highlights": [
        "No Atlas ticket changed status today. Nov 2nd Sprint items all closed; only the CRM Kanban epic (ATLAS-304, due 31 Dec) remains.",
    ],
    "risks": [
        ["ATLAS-304 due 31 Dec with no December sprint yet", "Epic not broken down", "Split into sprint stories", "Saurabh Jain", "2 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "CRM Kanban epic (ATLAS-304) – 31 Dec 2026"),
    ],
    "resources": [
        ["Saurabh Jain", "ATLAS-304 in progress", "No past-due items", "Split ATLAS-304"],
        ["Nagamuni Valluri", "No open Atlas items", "Available", "Assign December work"],
    ],
    "mgmt": [
        "Close the Nov 2nd Sprint and start December.",
    ],
    "focus": [
        "Plan the December sprint; split ATLAS-304.",
    ],
})

project({
    "name": "6. Uvation Pulse (PULSE)",
    "break": True,
    "highlights": [
        "No Pulse sprint since October in Jira. October 2nd Sprint (still open): 3 tickets – 3 Done.",
    ],
    "risks": [
        ["No Pulse sprint planned for December", "Pulse work not scheduled", "Plan next sprint", "Naveen Jangid", "2 Dec"],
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
        "Closed: CSM dashboard subtasks UC-403–407, 422; Comm Hub story UC-423 with UC-424–427; RFQ story UC-428 – Shivam Dhoundiyal.",
        "Sprint items UC-59, 70, 170, 174, 434 passed their 30 Nov due date.",
    ],
    "risks": [
        ["8 subtasks of closed stories UC-23, 408 still in UAT", "Jira status inconsistent", "Close or re-date", "Ankit Saxena", "2 Dec"],
        ["UC-70, 170, 174 still In Dev after sprint end", "Handoff and gateway goals slip", "Carry into December", "Ankit Saxena / Nareddy Shiva Prasad Reddy", "2 Dec"],
    ],
    "deps": [],
    "milestones": [],
    "resources": [
        ["Ankit Saxena", "UC-59 UAT; UC-70 In Dev; UC-68 To Do; 8 UAT subtasks", "10 past due", "Close UC-23, 408 subtasks"],
        ["Nareddy Shiva Prasad Reddy", "UC-170, 174 In Dev; UC-434 in progress", "3 past due", "Close UC-434"],
        ["Shivam Dhoundiyal", "16 UC items closed; USP-4512 in progress", "1 past due", "Close USP-4512"],
    ],
    "mgmt": [
        "Close the Nov 2nd Sprint and start December.",
    ],
    "focus": [
        "Close UAT subtasks under UC-23 and UC-408.",
    ],
})

project({
    "name": "8. AI Factory Visualise – USP (AFVU)",
    "break": True,
    "highlights": [
        "Meeting email fixes AFVU-497, 498 moved to In Review (Yash Janeshwar); AFVU-505 reassigned to Ankit Sharma, still Dependent. Nov 2nd Sprint (ended 29 Nov) still active in Jira.",
    ],
    "risks": [
        ["GPUaaS AFVU-214, 259–262 and DSX POD price (AFVU-352) past due", "GPUaaS release not ready", "Finish before switch-on (AFVU-480)", "Anshul Bhargava", "2 Dec"],
        ["AFVU-495 (past due) and AFVU-489 unassigned", "Release prep and bug unowned", "Assign both", "Anshul Bhargava", "2 Dec"],
    ],
    "deps": [
        ["DSX POD real price (AFVU-352)", "Open", "DSX POD go-live", "Business", TBC],
        ["Join Meeting button fix (AFVU-505, S2)", "Dependent", "Button missing in booking emails", "Ankit Sharma", TBC],
    ],
    "milestones": [],
    "resources": [
        ["Anshul Bhargava", "AFVU-214, 259, 260, 262, 352, 480; USP-4438", "6 past due", "Finish GPUaaS items"],
        ["Yash Janeshwar", "AFVU-497, 498 In Review", "2 past due", "Close review"],
        ["Aman prakash", "AFVU-261; USP-4511 in progress", "2 past due", "Close AFVU-261"],
    ],
    "mgmt": [
        "Assign AFVU-495 and AFVU-489; close the Nov 2nd Sprint and start the next.",
    ],
    "focus": [
        "Assign and start production DB set-up (AFVU-495).",
        "Finish GPUaaS hardening (AFVU-214) and AFVU-259–262.",
    ],
})
