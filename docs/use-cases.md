# PipesHub use-case gallery

Real questions people ask an AI assistant once it is connected to PipesHub. They work the same way in any assistant or agent that supports MCP (the standard way AI assistants connect to tools and data).

Each entry shows the situation, a prompt you can copy, what PipesHub does behind the scenes, and which apps the answer comes from. The examples use a fictional company, Quillfeather Logistics.

How every answer works:

- PipesHub searches the company's connected apps first, then reads the most relevant sources. The assistant writes the answer from what PipesHub returns.
- Every fact in the answer is cited, so you can open the source and check it.
- If nothing relevant is found, the assistant says so plainly instead of guessing.
- On PipesHub Cloud/Pro, Business and Enterprise, people only get answers from content they can open in the source apps.

---

## HR and people operations

### 1. Parental leave
**Scenario:** A team lead is expecting a baby and wants to plan time off before telling their manager.
**Prompt:** "How many weeks of parental leave do I get, and who do I need to tell first? Use the current policy and cite it."
**What PipesHub does:** Finds the leave policy and returns the relevant sections with their dates and links, so the assistant can use the current version.
**Data:** Google Drive or SharePoint (HR policies), Confluence (HR handbook).

### 2. Working from abroad
**Scenario:** An analyst wants to spend three weeks working from another country.
**Prompt:** "Can I work from Portugal for three weeks? What does the remote-work policy say, and who approves it?"
**What PipesHub does:** Searches policy documents and past HR answers in Slack, then cites the rule and the approval step.
**Data:** SharePoint or Google Drive (policies), Slack (HR help channel).

### 3. Checking for policy changes
**Scenario:** An HR partner needs to tell managers what changed in the expense policy this year.
**Prompt:** "Has the expense policy changed this year? List each change with its date and source."
**What PipesHub does:** Finds every version of the policy with its date, so the assistant can list the differences and cite each version.
**Data:** Google Drive, SharePoint, Confluence.

## IT and internal help desk

### 4. Laptop request
**Scenario:** A new hire's laptop is too slow and they don't know how to ask for a new one.
**Prompt:** "How do I request a new laptop, and how long does it usually take?"
**What PipesHub does:** Finds the IT request process and recent discussions about turnaround time, and cites both.
**Data:** Confluence (IT runbooks), Jira (IT service tickets), Slack (IT help channel).

### 5. Approved tools for customer data
**Scenario:** A marketer wants to upload a customer list to a new tool and isn't sure it is allowed.
**Prompt:** "Which tools are approved for customer data? If this one isn't listed, say so."
**What PipesHub does:** Finds the approved-tools list and the data-handling policy, and answers only from them.
**Data:** Confluence, SharePoint.

## Sales

### 6. Account brief before a call
**Scenario:** An account executive has a renewal call in ten minutes.
**Prompt:** "Give me a one-page brief on Quillfeather's biggest customer account: open support issues, the last three call notes, and current contract terms. Cite each item."
**What PipesHub does:** Pulls related records from several apps so the assistant can assemble one brief with a source for each line.
**Data:** Jira (support issues), Google Drive (call notes, contracts), Slack (account channel).

### 7. What we told customers before
**Scenario:** A customer asks a sales engineer whether single sign-on is included in a lower plan.
**Prompt:** "What have we told customers about single sign-on on the Starter plan, and what does the current pricing doc say?"
**What PipesHub does:** Finds past answers in threads and the current pricing document, and points out if they disagree.
**Data:** Slack, Google Drive, Confluence.

## Customer support

### 8. Has this bug been seen before?
**Scenario:** A support agent gets a ticket with an unfamiliar error message.
**Prompt:** "Has anyone reported the error 'label batch rejected' before? Link the ticket and any workaround."
**What PipesHub does:** Searches tickets and support threads for the error, and returns matches with their status and fixes.
**Data:** Jira, Slack.

### 9. Drafting a cited reply
**Scenario:** A support agent wants a first draft they can trust.
**Prompt:** "Draft a reply to this customer using only our docs and resolved tickets. Cite every fact and flag anything you're unsure about." (then paste the question)
**What PipesHub does:** Finds the relevant help articles and resolved tickets so the assistant can write a reply grounded in them.
**Data:** Confluence (help center), Jira (resolved tickets).

## Operations

### 10. What did we decide?
**Scenario:** An operations manager returns from leave and needs to catch up on a decision.
**Prompt:** "What did we decide about the new warehouse shift pattern, and when? Show the thread and the document."
**What PipesHub does:** Links the Slack discussion, the meeting notes and the final document, and gives the decision with its date and sources.
**Data:** Slack, Google Drive, Confluence.

### 11. Current version of a rate card
**Scenario:** A planner needs today's carrier rates, and there are several copies in shared folders.
**Prompt:** "Find the current carrier rate card and tell me what changed from the previous one."
**What PipesHub does:** Finds the latest version and the one before it, so the assistant can compare them and cite both.
**Data:** Google Drive, SharePoint.

## Engineering

### 12. Why the code works this way
**Scenario:** A developer finds an odd workaround and wants to know why it exists before removing it.
**Prompt:** "Why does the shipment-tracking service skip validation for internal callers? Search tickets and design docs."
**What PipesHub does:** Finds the design doc and the ticket that introduced the change, and explains the reason with links.
**Data:** Confluence (design docs), Jira (tickets).

### 13. Incident history
**Scenario:** An on-call engineer sees an alert for a service they don't know well.
**Prompt:** "Has the label-printing service had incidents in the last six months? Give the root cause of each and link the postmortems."
**What PipesHub does:** Finds incident tickets, postmortems and the related Slack threads, and summarizes each incident with sources.
**Data:** Jira, Confluence, Slack.

### 14. Who owns this service?
**Scenario:** A developer needs a reviewer for a change to a shared service.
**Prompt:** "Who owns the billing-export service, and which channel do they use? Cite where that's written down."
**What PipesHub does:** Finds the ownership record or runbook and the team's channel, and cites them.
**Data:** Confluence, Slack.

### 15. Architecture decisions
**Scenario:** A tech lead is about to propose a change and wants to check past decisions first.
**Prompt:** "Is there a decision record about moving scheduled jobs to a queue? Summarize it, or tell me if none exists."
**What PipesHub does:** Searches decision records and design proposals, and answers "not found" if there is nothing.
**Data:** Confluence, Google Drive.

## New joiners

### 16. First week reading list
**Scenario:** A new operations analyst wants to get up to speed without asking the same questions as everyone else.
**Prompt:** "I just joined the operations team. What are the five documents I should read first, and why?"
**What PipesHub does:** Finds onboarding guides and team overview documents so the assistant can explain each pick with a link.
**Data:** Confluence, Google Drive, SharePoint.

### 17. Team jargon
**Scenario:** A new hire keeps hearing acronyms in meetings.
**Prompt:** "What do LTL, POD and the 'Friday cut-off' mean in our team? Cite where each is explained."
**What PipesHub does:** Finds glossary pages and the threads where terms are explained, and cites them.
**Data:** Confluence, Slack.

## Finance and legal

### 18. Contract terms
**Scenario:** A finance analyst needs the payment terms in a supplier contract.
**Prompt:** "What are the payment terms and the notice period in our contract with the main packaging supplier?"
**What PipesHub does:** Finds the signed contract (not earlier drafts) and quotes the relevant clauses with the source.
**Data:** SharePoint, Google Drive.

### 19. Approval limits
**Scenario:** A manager wants to know if they can approve a purchase themselves.
**Prompt:** "What's the spending limit I can approve without finance sign-off? Use the current delegation-of-authority document."
**What PipesHub does:** Finds the current approval matrix and answers from it, citing the version.
**Data:** SharePoint, Confluence.

### 20. A question with no answer in the documents
**Scenario:** Someone asks about a policy that was never written down.
**Prompt:** "What is our policy on bringing pets to the office?"
**What PipesHub does:** Searches the connected apps, finds nothing relevant, and the assistant says plainly that there is no written policy instead of making one up.
**Data:** Whatever apps are connected.
