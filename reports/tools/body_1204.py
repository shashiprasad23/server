TBC = "TBC"
title_p = doc.add_paragraph(); _r = title_p.add_run("Daily Sprint Status Report"); _r.bold = True; _r.font.size = Pt(16)
doc.add_paragraph().add_run("Date: 4 Dec 2026  |  Current sprint & Retrospective").italic = True

project({
    "name": "1. Web Marketplace (MT)",
    "highlights": [
        "Store Credit/RMA (MT-1795, shubham kuchwar), General (MT-1793, Naman Bapna) and MT-1843, 1859 (Naveen Jangid) moved to Ready For Prod. Closed: RMA status fix (MT-1844), Figma validation (MT-1891). Amasty RFQ in-house (MT-1865) started.",
    ],
    "risks": [
        ["Retrospective items MT-1793, 1795, 1822 and subtasks all Ready For Prod, not released", "Nov work not live", "Release batch", "Naveen Jangid / Naman Bapna / shubham kuchwar", "5 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "RMA flow design (MT-1886) – 4 Dec 2026 (today); December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Naveen Jangid", "MT-1844 closed; MT-1822, 1843, 1859 RfP; MT-1886, 1892 in progress", "1 past due", "Release MT-1822"],
        ["Naman Bapna", "MT-1793 RfP; MT-1856, 1860 To Do", "1 past due", "Release MT-1793"],
        ["shubham kuchwar", "MT-1795 RfP; MT-1858 Dev; MT-1865 in progress", "1 past due", "Release MT-1795"],
    ],
    "mgmt": [
        "Approve a production release for MT-1822, 1793, 1795 and their subtasks.",
    ],
    "focus": [
        "Release MT-1822, 1793, 1795; close MT-1886 RMA design.",
    ],
})

project({
    "name": "2. Web Marketing (MR)",
    "break": True,
    "highlights": [
        "Design-doc bug fixes (MR-1564) moved to Ready for Prod (Kunal Jangid). CMS video assets (MR-1653, Vishnu kumar yadav) passed its 3 Dec due date in Dev.",
    ],
    "risks": [
        ["MR-1488 (CMS hardening), MR-1570, 1631, 1467 Ready for Prod, not released", "Security and content fixes not live", "Release", "Vishnu kumar yadav / Kunal Jangid", "5 Dec"],
        ["LCP/INP (MR-1498, 1504), SonarCloud (MR-1510) and MR-1556 past 30 Nov in Retrospective", "Performance goals slip", "Re-date or move to MR-1596", "Kunal Jangid", "5 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "WordPress email OTP 2FA (MR-1621) – 8 Dec 2026; December 1st Sprint – 15 Dec 2026"),
    ],
    "resources": [
        ["Kunal Jangid", "MR-1564 RfP; MR-1498, 1504, 1510, 1556, 1596 in progress; MR-1532, 1565, 1571 Code Review", "7 past due", "Re-plan into December"],
        ["Vishnu kumar yadav", "MR-1488, 1547, 1560–1563, 1570, 1631 RfP; MR-1612, 1653 in progress", "4 past due", "Release batch"],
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
        "S1 Document API 502 fix (USP-4231) moved to Tested in Dev – Cășvan Marcel. Dec 1st Sprint (1–15 Dec) still not started in Jira.",
    ],
    "risks": [
        ["S1 Document API fix (USP-4231) tested in Dev, not released", "Document flows fail in production", "Test and release", "Cășvan Marcel", "5 Dec"],
        ["6 Dec sprint items already past their 30 Nov due date (USP-3784, 4073, 4231, 4279, 4304, 4334)", "Sprint starts behind", "Re-date on sprint start", "Cășvan Marcel / Silviu Oltean", "5 Dec"],
    ],
    "deps": [],
    "milestones": [
        ("Key milestone:", "Subscription upgrade (USP-4343 stories) – 15 Dec 2026"),
    ],
    "resources": [
        ["Cășvan Marcel", "USP-4231 (S1) Tested in Dev; USP-3784, 4073, 4279 To Do; 8 upgrade stories To Do", "4 past due", "Release USP-4231"],
        ["Silviu Oltean", "USP-4480 in progress; USP-4304, 4334 To Do; USP-4540 To Do", "2 past due", "Re-date"],
    ],
    "mgmt": [
        "Start the USP Dec 1st Sprint in Jira and close the Nov 2nd Sprint.",
    ],
    "focus": [
        "Release USP-4231; re-date past-due sprint items.",
    ],
})

project({
    "name": "4. Web Identity (ID)",
    "break": True,
    "highlights": [
        "Closed: no Rewards references in B2C emails (ID-783) – Ankit Sharma. Signup T&C/Privacy endpoints (ID-789) moved to Dev Testing (now r.jaiswal).",
    ],
    "risks": [
        ["S2 Safari reload after password change (ID-787) open", "Users stuck after password change", "Fix first", "Saravana Kumar", "5 Dec"],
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
        "Closed: lead communication, pipeline stages and reporting clarity (ATLAS-368) – Saurabh Jain. ATLAS-304, 374 in progress; ATLAS-211 To Do.",
    ],
    "risks": [],
    "deps": [],
    "milestones": [
        ("Key milestone:", "December 1st Sprint – 15 Dec 2026; CRM Kanban epic (ATLAS-304) – 31 Dec 2026"),
    ],
    "resources": [
        ["Saurabh Jain", "ATLAS-368 closed; ATLAS-304 in progress; ATLAS-211 To Do", "No past-due items", "Start ATLAS-211"],
        ["Nagamuni Valluri", "ATLAS-374 in progress", "On track", "Progress ATLAS-374"],
    ],
    "mgmt": [],
    "focus": [
        "Start ATLAS-211; progress ATLAS-374.",
    ],
})

project({
    "name": "6. Uvation Pulse (PULSE)",
    "break": True,
    "highlights": [
        "No Pulse sprint for December; October 2nd Sprint still open with 3 tickets, all Done.",
    ],
    "risks": [
        ["No Pulse sprint planned for December", "Pulse work not scheduled", "Plan next sprint", "Naveen Jangid", "5 Dec"],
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
        ["8 subtasks of closed stories UC-23, 408 still in UAT", "Jira status inconsistent", "Close or re-date", "Ankit Saxena", "5 Dec"],
        ["Plan comparison for signed-in users (UC-64) due 6 Dec, not started", "Early sprint slip", "Start now", "Ankit Saxena", "5 Dec"],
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
        "End-to-end Book a Meeting testing (AFVU-552) started – r.jaiswal. Meeting email fixes AFVU-497, 498 no longer in the Retrospective sprint.",
    ],
    "risks": [
        ["GPUaaS AFVU-214, 259–262 and DSX POD price (AFVU-352) past due in Retrospective", "GPUaaS release not ready", "Finish before switch-on (AFVU-480)", "Anshul Bhargava", "5 Dec"],
        ["S2 PDF missing images (AFVU-557)", "Customer-facing defect", "Fix first", "Anshul Bhargava", "5 Dec"],
        ["AFVU-495 (past due) and AFVU-489 unassigned", "Release prep and bug unowned", "Assign both", "Anshul Bhargava", "5 Dec"],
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
        ["Aman prakash", "AFVU-261, 541 in progress", "1 past due", "Close AFVU-261"],
    ],
    "mgmt": [
        "Assign AFVU-495 and AFVU-489.",
    ],
    "focus": [
        "Assign AFVU-495; fix S2 AFVU-557; finish GPUaaS AFVU-214, 259–262.",
    ],
})
