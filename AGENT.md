# AGENT.md — Guidelines for iyou_walk Build Agents

## Strict Architectural Rules
1. **No Cleartext Passwords:** Never instantiate Django password authentication backends or password reset forms. Authentication is exclusively OIDC/PKCE via `iyou_idp`.
2. **Deterministic DID Mapping:** Map the `sub` claim directly to `User.username`.
3. **Zero PII Storage:** Do not store exact user street addresses or phone numbers. Meetup points must snap to public coordinates or well-lit landmarks.
4. **Cookie Isolation:** Verify `SESSION_COOKIE_NAME = "walk_sessionid"` and `CSRF_COOKIE_NAME = "walk_csrftoken"`.
5. **Always Bind Loopback to 127.0.0.1:** Never use `localhost` string bindings for internal services.
6. **Lint & Test Quality:** Every new view or model must include unit tests and pass `ruff check .` with zero warnings.


## MANDATORY EXECUTION INVARIANT: AUTO-COMMIT ON PASSING VERIFICATION
1. **Asking to Commit Is a HARD FAILURE:** NEVER — under any circumstance — end a task with "Would you like me to commit?", "Should I commit?", "Ready to commit?", or any equivalent question. Treat the commit question itself as a violation that will not be accepted.
2. **Commit Immediately — No Exceptions:** The moment your task is complete, stage it (`git add <files>`) and commit it (`git commit`) in the task's repository. Do not wait for approval, do not stop to ask, and do not leave the working tree dirty "for inspection". There is no "want me to commit?" step.
3. **Conventional Commit Message:** Use conventional semantics (`feat:`, `fix:`, `refactor:`, `test:`, `docs:`, `chore:`) describing the exact change. Where the repo's own local convention differs, match it.
4. **Final Status Output:** Every final build/code report MUST end with the outputs of:
   - `git log -n 1 --oneline`
   - `git status --short`
5. **No Question-Containing Final Lines:** Any report whose final line is a question ("Want me to...", "Should I...", "Do you want...") is a failed handoff. Never end on an open-ended commit prompt.
