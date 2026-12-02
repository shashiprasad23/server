TBC = "TBC"
title_p = doc.add_paragraph(); _r = title_p.add_run("Daily Sprint Status Report"); _r.bold = True; _r.font.size = Pt(16)
doc.add_paragraph().add_run("Date: 2 Dec 2026  |  Current sprint & Retrospective").italic = True

project({
    "name": "1. Web Marketplace (MT)",
    "highlights": [
        "December 1st Sprint started (2–14 Dec): MT-1856, 1858, 1862, 1865, 1886. Nov leftovers MT-1793, 1795, 1822 moved to Retrospective.",
        "Closed: DEV corrections MT-1846, 1848 and production issues MT-1852 – Naveen Jangid. Sales Dashboard subtasks MT-1823–1825 to Ready For Prod.",
    ],
    "risks": [
        ["Sales Dashboard (MT-1822) and all subtasks Ready For Prod, not released", "Dashboard not live", "Release", "Naveen Jangid / Naman Bapna", "3 Dec"],
        ["Store Credit/RMA (MT-1795) past 30 Nov while RMA fixes MT-1858, 1886 start", "RMA rebuild slipping", "Re-date MT-1795", "shubham kuchwar", "3 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "RMA flow design (MT-1886) – 4 Dec 2026; December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Naveen Jangid", "MT-1846, 1848, 1852 closed; MT-1822 RfP; MT-1886 in progress", "1 past due", "Release MT-1822"],
        ["Naman Bapna", "MT-1793 in progress; MT-1856, 1860 To Do", "1 past due", "Close MT-1793"],
        ["shubham kuchwar", "MT-1795 in progress; MT-1858 Dev; MT-1865 To Do", "1 past due", "Re-date MT-1795"],
    ],
    "mgmt": [
        "Approve the Sales Dashboard (MT-1822) production release.",
    ],
    "focus": [
        "Release MT-1822; progress MT-1886 RMA design.",
    ],
})

project({
    "name": "2. Web Marketing (MR)",
    "break": True,
    "highlights": [
        "December 1st Sprint started (2–14 Dec): MR-1277, 1596, 1597, 1612, 1621. Closed: Microsoft Bookings (MR-1362), async ticket fallback (MR-1476), MR-1558, 1559, 1569.",
        "Content updates MR-1560–1563, 1570 moved to Ready for Prod (Vishnu kumar yadav); MR-1565, 1571, 1532 to UAT Testing (Kunal Jangid).",
    ],
    "risks": [
        ["MR-1488 (CMS hardening), MR-1570, 1631, 1467 Ready for Prod, not released", "Security and content fixes not live", "Release", "Vishnu kumar yadav / Kunal Jangid", "3 Dec"],
        ["LCP/INP (MR-1498, 1504), SonarCloud (MR-1510) and MR-1556 past 30 Nov in Retrospective", "Performance goals slip", "Re-date or move to MR-1596", "Kunal Jangid", "3 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "WordPress email OTP 2FA (MR-1621) – 8 Dec 2026; December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Kunal Jangid", "MR-1362, 1476, 1558, 1559 closed; MR-1498, 1504, 1510, 1556 in progress; MR-1565, 1571 UAT", "7 past due", "Re-plan into December"],
        ["Vishnu kumar yadav", "MR-1488, 1560–1563, 1570, 1631 RfP; MR-1612 in progress", "3 past due", "Release batch"],
    ],
    "mgmt": [
        "Approve a production release for MR-1488, MR-1560–1563, 1570, 1631.",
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
        "Dec 1st Sprint (1–15 Dec) planned but not started in Jira. Closed: ACS chat webhook (USP-4441) and hub tenant switch (USP-4470) – Silviu Oltean.",
        "Deployed in Dev: service-request timeline (USP-4479) and auto-close (USP-4482) – Cășvan Marcel; subscription seats in chats (USP-4484) – Silviu Oltean.",
    ],
    "risks": [
        ["S1 Document API 502 (USP-4231) still To Do, now past 30 Nov", "Document flows fail in production", "Start first", "Cășvan Marcel", "3 Dec"],
        ["6 Dec sprint items already past their 30 Nov due date (USP-3784, 4073, 4231, 4279, 4304, 4334)", "Sprint starts behind", "Re-date on sprint start", "Cășvan Marcel / Silviu Oltean", "3 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "Subscription upgrade (USP-4343 stories) – 15 Dec 2026"),
    ],
    "resources": [
        ["Cășvan Marcel", "USP-4231 (S1), 3784, 4073, 4279 To Do; 8 upgrade stories To Do", "4 past due", "Start USP-4231"],
        ["Silviu Oltean", "USP-4441, 4470 closed; USP-4304, 4334 To Do; USP-4540 new", "2 past due", "Re-date"],
    ],
    "mgmt": [
        "Start the USP Dec 1st Sprint in Jira and close the Nov 2nd Sprint.",
    ],
    "focus": [
        "Start USP-4231; re-date past-due sprint items.",
    ],
})

project({
    "name": "4. Web Identity (ID)",
    "break": True,
    "highlights": [
        "December 1st Sprint started (2–14 Dec): ID-779, 787–792. Closed: B2C validation fixes ID-781, 782 (r.jaiswal). Meeting notification backend ID-791, 792 in UAT Testing (Yash Janeshwar).",
    ],
    "risks": [
        ["S2 Safari reload after password change (ID-787) open", "Users stuck after password change", "Fix first", "Saravana Kumar", "3 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "Refresh-token revocation (ID-779) – 11 Dec 2026; December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Saravana Kumar", "ID-787 in progress; ID-779, 789, 790 To Do", "No past-due items", "Fix ID-787"],
        ["Yash Janeshwar", "ID-788 Dev Testing; ID-791, 792 UAT; AFVU-555, 556", "No past-due items", "Close UAT"],
        ["Ankit Sharma", "ID-783 in progress; AFVU-505 Dependent; AFVU-543", "2 past due", "Close ID-783"],
    ],
    "mgmt": [],
    "focus": [
        "Fix ID-787; close UAT on ID-791, 792.",
    ],
})

project({
    "name": "5. Uvation Atlas (ATLAS)",
    "break": True,
    "highlights": [
        "December 1st Sprint started (2–15 Dec): next action/Today list (ATLAS-211), lead communication and pipeline clarity (ATLAS-368) – Saurabh Jain; lead journey validation (ATLAS-374) – Nagamuni Valluri.",
    ],
    "risks": [],
    "deps": [],
    "milestones": [
        ("Key milestone:", "December 1st Sprint – 15 Dec 2026; CRM Kanban epic (ATLAS-304) – 31 Dec 2026"),
    ],
    "resources": [
        ["Saurabh Jain", "ATLAS-304, 368 in progress; ATLAS-211 To Do", "No past-due items", "Start ATLAS-211"],
        ["Nagamuni Valluri", "ATLAS-374 in progress", "On track", "Progress ATLAS-374"],
    ],
    "mgmt": [],
    "focus": [
        "Start ATLAS-211; progress ATLAS-368, 374.",
    ],
})

project({
    "name": "6. Uvation Pulse (PULSE)",
    "break": True,
    "highlights": [
        "No December Pulse sprint created; October 2nd Sprint still open with 3 tickets, all Done.",
    ],
    "risks": [
        ["No Pulse sprint planned for December", "Pulse work not scheduled", "Plan next sprint", "Naveen Jangid", "3 Dec"],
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
        "December 1st Sprint started (2–14 Dec): UC-58, 64, 65, 67, 71, 436, 438. Nov carry-overs UC-59, 70, 170, 174, 434 moved to Retrospective, past their 30 Nov due date.",
    ],
    "risks": [
        ["8 subtasks of closed stories UC-23, 408 still in UAT", "Jira status inconsistent", "Close or re-date", "Ankit Saxena", "3 Dec"],
        ["Plan comparison for signed-in users (UC-64) due 6 Dec, not started", "Early sprint slip", "Start now", "Ankit Saxena", "3 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "UC-64 – 6 Dec 2026; UC-65 – 13 Dec 2026; December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Ankit Saxena", "UC-59 UAT; UC-70 In Dev; UC-67 in progress; UC-64, 65, 68, 71 To Do; 8 UAT subtasks", "10 past due", "Close UC-23, 408 subtasks"],
        ["Nareddy Shiva Prasad Reddy", "UC-170, 174 In Dev; UC-58, 434 in progress", "3 past due", "Close UC-434"],
        ["Shivam Dhoundiyal", "UC-436 in progress; UC-438 To Do", "No past-due items", "Progress UC-436"],
    ],
    "mgmt": [],
    "focus": [
        "Close UAT subtasks under UC-23, 408; start UC-64.",
    ],
})

project({
    "name": "8. AI Factory Visualise – USP (AFVU)",
    "break": True,
    "highlights": [
        "December 1st Sprint started (2–14 Dec): GPUaaS config/API validation (AFVU-541), QA AFVU-551–554 (r.jaiswal), site capacity BE/FE AFVU-555, 556 (Yash Janeshwar). Meeting email fixes AFVU-497, 498 reassigned to r.jaiswal (In Review).",
    ],
    "risks": [
        ["GPUaaS AFVU-214, 259–262 and DSX POD price (AFVU-352) past due in Retrospective", "GPUaaS release not ready", "Finish before switch-on (AFVU-480)", "Anshul Bhargava", "3 Dec"],
        ["AFVU-495 (past due) and AFVU-489 unassigned", "Release prep and bug unowned", "Assign both", "Anshul Bhargava", "3 Dec"],
    ],
    "deps": [
        ["DSX POD real price (AFVU-352)", "Open", "DSX POD go-live", "Business", TBC],
        ["Join Meeting button fix (AFVU-505, S2)", "Dependent", "Button missing in booking emails", "Ankit Sharma", TBC],
    ],
    "milestones": [
        ("Key milestone:", "December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Anshul Bhargava", "AFVU-214, 259, 260, 262, 352, 480, 463, 464 open", "5 past due", "Finish GPUaaS items"],
        ["r.jaiswal", "AFVU-487, 497, 498; QA AFVU-551–554", "3 past due", "Close AFVU-497, 498 review"],
        ["Aman prakash", "AFVU-261, 541 in progress", "1 past due", "Close AFVU-261"],
    ],
    "mgmt": [
        "Assign AFVU-495 and AFVU-489.",
    ],
    "focus": [
        "Assign and start production DB set-up (AFVU-495).",
        "Finish GPUaaS hardening (AFVU-214) and AFVU-259–262.",
    ],
})
