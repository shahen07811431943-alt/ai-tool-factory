# Android client plan

Recommended client: Kotlin + Jetpack Compose.

Screens:
- Chat/workspace: prompt input, attachments, task status.
- Task detail: plan, tool calls, approvals, logs.
- Projects: generated files, versions, download/export.
- MCP connections: configured servers, connection status, exposed tools.
- Settings: model provider, quotas, security approvals.

The Android client should call the FastAPI control plane over HTTPS. Do not embed provider API keys in the APK. Use server-side credentials and short-lived user sessions.
