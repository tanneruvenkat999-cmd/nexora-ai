# NEXORA AI — Demo Runbook

This runbook is for a repeatable, honest 5–7 minute product demonstration.

## What the current build demonstrates

- Administrator sign-in and client account creation
- Client-isolated projects
- 15 selectable specialist role profiles
- Task submission into a pending-approval queue
- Explicit administrator approval or rejection
- Model-backed text execution after approval
- Task status, generated output, and audit events

**Important scope boundary:** the current agents produce text deliverables. They do not edit a customer's repository, run generated code, create pull requests, or deploy applications. Those capabilities belong to the next product phase.

## 1. Deployment preflight

Before presenting:

1. Deploy the Render Blueprint from this repository and review the current hosting/database charges.
2. Configure `ADMIN_EMAIL`, a strong `ADMIN_PASSWORD`, `OPENAI_API_KEY`, and a generated `JWT_SECRET` of at least 32 characters.
3. Confirm `DATABASE_URL` is connected to the Render PostgreSQL database.
4. Confirm `CORS_ORIGINS` matches the deployed HTTPS origin.
5. Open `/health` and confirm the response reports both `status: ok` and `database: connected`.
6. Open `/docs` and confirm the API documentation loads.
7. Sign in through the dashboard and verify the 15 specialist roles load.
8. Check the OpenAI API account has available billing/credits. A configured key alone does not guarantee successful model requests.

Do not describe the deployment as live until these checks have passed against the actual deployed URL.

## 2. Load repeatable sample data

Run this from the Render service Shell after the application has initialized its database:

```bash
python -m scripts.seed_demo
```

The script is idempotent. It creates the **Demo Client Portal** project and three pending-approval sample tasks if they do not already exist. It does not call the model or create fake completed outputs.

## 3. Suggested 5–7 minute walkthrough

1. **Sign in (30 sec):** sign in as the administrator and point out the dashboard.
2. **Specialist team (45 sec):** open the specialist selector and show the 15 available roles. Explain that these are role profiles in the current release.
3. **Project workspace (45 sec):** select **Demo Client Portal** and explain the sample business brief.
4. **Task intake (60 sec):** submit a task to the Software Architect or QA Engineer. Show that it enters `pending_approval`.
5. **Human control (60 sec):** approve the task as administrator. Explain that execution is blocked until approval.
6. **Execution (1–2 min):** execute the approved task and show the model-generated text result. This requires a working OpenAI API key and billing.
7. **Traceability (30 sec):** open `/audit` in the API docs to show approval and execution events.

For a second task, demonstrate rejection and show that a rejected task cannot be executed.

## 4. Example live task

**Agent:** QA Engineer

**Instruction:**

> Create a concise but practical test plan for the Demo Client Portal. Include authentication, client data isolation, project access, task approval rules, invalid input, accessibility, and failure handling. For each test, state the expected result. Do not claim that tests were run.

This is a good demo task because the output can be evaluated on screen and does not imply that the application actually ran tests.

## 5. Troubleshooting

| Symptom | Check |
|---|---|
| Dashboard does not load | Render service deploy logs and the root route |
| Health check fails | Database URL, PostgreSQL availability, and application logs |
| Cannot sign in | Confirm admin environment variables and use the configured email/password |
| Agent list is empty | Confirm sign-in succeeded and `GET /agents` returns 15 entries |
| Execute returns a model error | Confirm `OPENAI_API_KEY`, model access, API billing, and outbound connectivity |
| Sample tasks are missing | Run the seed command in the web service Shell and refresh the project list |
| Browser requests fail | Confirm `CORS_ORIGINS` exactly matches the deployed origin |

Never paste API keys, passwords, bearer tokens, or database URLs into screenshots, presentations, or public issue reports.

## 6. Claims to use in the presentation

Safe, accurate description:

> NEXORA AI is a human-governed AI software-agency foundation. It provides client and project workspaces, 15 specialist role profiles, approval-controlled task execution, model-generated text deliverables, and an audit trail.

Do not yet claim autonomous multi-agent orchestration, repository modification, code execution, automated pull requests, or customer application deployment. These are planned Stage 2 capabilities.
