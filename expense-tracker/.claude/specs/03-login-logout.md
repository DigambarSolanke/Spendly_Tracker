# Spec: Login and Logout

## Overview

The `/login` route currently only handles GET requests and the `login.html` template has a POST form with no backend to process it. The `/logout` route is a plain-text placeholder. This feature implements the full authentication cycle: accepting credentials, verifying the password hash, storing the user's identity in the session, redirecting to the dashboard, and clearing the session on logout. Login is the gate that protects every feature from Step 04 onward (profile, expense CRUD).

## Depends on

- Step 01 (Database Setup) — users table with `email` and `password_hash` columns, `get_db()` available.
- Step 02 (Registration) — users can create accounts with hashed passwords.

## Routes

- `GET /login` — render the sign-in form (already exists, keep as-is)
- `POST /login` — validate credentials, set session, redirect to dashboard
- `GET /logout` — clear session, redirect to landing page

## Database changes

No database changes. The `users` table from Step 01 is sufficient — login reads `email`, `password_hash`, and `id` to authenticate.

## Templates

- **Modify:** `templates/login.html` — the form already submits via POST to `/login`. Add inline error display for invalid credentials. Ensure it extends `base.html` and uses CSS variables.
- No new templates needed.

## Files to change

- `app.py` — implement `POST /login` route with credential verification and session management; update `/logout` to clear session and redirect
- `templates/login.html` — add error message block for invalid credentials (form already submits correctly)

## Files to create

None.

## New dependencies

No new pip packages. Use `check_password_hash` from `werkzeug.security` (already available in the `werkzeug` dependency) and Flask's built-in `session` object.

## Rules for implementation

- No SQLAlchemy or ORMs
- Parameterised queries only — no string formatting in SQL
- Passwords verified with `werkzeug.security.check_password_hash` (never store or compare plaintext)
- Use Flask `session` to track the logged-in user (`session['user_id']`)
- Session key is `user_id` (integer); store nothing sensitive in the session
- Use CSS variables — never hardcode hex values
- All templates extend `base.html`
- After successful login, redirect to `/` (landing) — dashboard route will be added in Step 04
- After logout, redirect to `/` (landing) with a flash confirmation
- Use Flask `flash()` messages for error feedback on invalid login
- Clear the session completely on logout (not just removing one key)
- The navbar in `base.html` should show "Sign out" link when logged in and "Sign in" / "Get started" when logged out (implemented in Step 04, note here for awareness)

## Definition of Done

- [ ] Visiting `/login` shows the styled sign-in form
- [ ] Submitting correct credentials logs the user in and redirects to `/`
- [ ] `session['user_id']` is set to the user's id after login
- [ ] Submitting wrong email shows a flash error and re-renders the form
- [ ] Submitting wrong password shows a flash error and re-renders the form
- [ ] Submitting empty email or password shows validation errors
- [ ] Visiting `/logout` clears the session and redirects to `/`
- [ ] A flash message confirms successful logout on the landing page
- [ ] Logged-in user cannot access `/login` — redirects to `/` (optional but recommended)
