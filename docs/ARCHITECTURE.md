# Architecture

## Components
1. Android client: chat, upload, approvals, task progress, artifact download.
2. FastAPI control plane: identity, projects, task state, audit events.
3. Model adapter: provider-neutral interface for tool calling.
4. Agent orchestrator: plan -> discover -> call -> inspect -> retry -> deliver.
5. MCP gateway: connects to approved MCP servers and exposes their tool schemas.
6. Tool factory: generates manifests, source files, and tests.
7. Validator: static checks, dependency policy, schema checks, signature/provenance.
8. Sandbox runner: ephemeral containers; no host mounts except scoped workspace; no network by default.
9. Registry: stores tool name, version, schema, MCP server, permissions, status, and test report.

## Tool lifecycle
`proposed -> generated -> static_checked -> sandbox_tested -> approved -> registered -> deprecated`

The model may propose a tool. It must not self-grant permissions or promote a tool to production without policy checks.

## MCP design
Use MCP clients in the control plane to connect to trusted servers. Prefer Streamable HTTP for remote services and stdio for local child processes. Treat every server as a capability boundary. Validate tool input/output schemas and apply per-tool authorization.

## Production hardening
- User authentication and per-user project isolation.
- Secret manager; never expose provider keys to generated tools.
- Resource quotas and execution timeouts.
- Network egress allowlist.
- Dependency pinning and vulnerability scanning.
- Audit log for tool calls and approvals.
- Human approval for publishing, deleting, sending, purchasing, or modifying external data.
- Backups and tool version rollback.
