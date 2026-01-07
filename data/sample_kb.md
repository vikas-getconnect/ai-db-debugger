# Sample KB

## Safety

- Prefer **SELECT-first** when generating destructive SQL.
- Use soft-delete patterns when possible.
- Require explicit user confirmation before performing DELETE / DROP / TRUNCATE.

## Permissions

- If a query fails with permission denied, propose alternatives and request the right role.

## Logging

- Always emit a trace of tool calls and results.
