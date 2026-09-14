# AGENT.md — Guidelines for iyou_walk Build Agents

## Strict Architectural Rules
1. **No Cleartext Passwords:** Never instantiate Django password authentication backends or password reset forms. Authentication is exclusively OIDC/PKCE via `iyou_idp`.
2. **Deterministic DID Mapping:** Map the `sub` claim directly to `User.username`.
3. **Zero PII Storage:** Do not store exact user street addresses or phone numbers. Meetup points must snap to public coordinates or well-lit landmarks.
4. **Cookie Isolation:** Verify `SESSION_COOKIE_NAME = "walk_sessionid"` and `CSRF_COOKIE_NAME = "walk_csrftoken"`.
5. **Always Bind Loopback to 127.0.0.1:** Never use `localhost` string bindings for internal services.
6. **Lint & Test Quality:** Every new view or model must include unit tests and pass `ruff check .` with zero warnings.


## MANDATORY EXECUTION INVARIANT: AUTO-COMMIT ON PASSING VERIFICATION
1. **Never Ask Permission to Commit:** NEVER conclude a build, fix, refactor, or test task with questions like "Would you like me to commit?", "Should I stage changes?", or "Ready to commit?". If system checks and tests pass, staging and committing is an immutable requirement.
2. **Atomic Execution:** Immediately upon successful verification (clean linters, passing tests, zero runtime errors), stage all modified and added files relevant to the task (`git add <files>`).
3. **Conventional Commit Message:** Commit immediately using conventional commit semantics (`feat:`, `fix:`, `refactor:`, `test:`, `docs:`) describing the exact change.
4. **Final Status Output:** Every final build report MUST end with the outputs of:
   - `git log -n 1 --oneline`
   - `git status --short`
