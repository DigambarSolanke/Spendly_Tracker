# Spec: Registration

## Overview

The `/register` route and `register.html` template already exist as placeholders. This feature implements the full registration flow: validating user input, hashing the password, inserting a new user into the `users` table, and redirecting to the login page on success. This is the entry point for new users to create an account in Spendly.

## Depends on

- Step 01 (Database Setup) — users table must exist with `get_db()`, `init_db()`, and `seed_db()`.

## Routes

- `GET /register` — display the registration form (already exists, keep as-is)
- `POST /register` — process form submission, validate, create user, redirect to `/login`

## Database changes

No database changes. The `users` table from Step 01 already has the required schema (`id`, `name`, `email`, `password_hash`, `created_at`).

## Templates

- **Modify:** `templates/register.html` — change from static placeholder to a working form that:
  - Submits via POST to `/register`
  - Has fields: Full Name, Email, Password, Confirm Password
  - Displays validation error messages inline
  - Shows flash success message after redirect
  - Uses CSS variables from `style.css` — never hardcode hex values
  - Extends `base.html`

## Files to change

- `app.py` — convert `/register` route to handle both GET and POST with validation logic
- `templates/register.html` — update to a complete, styled form with error display

## Files to create

None.

## New dependencies

No new pip packages. Use `flash` and `redirect` from Flask, `generate_password_hash` from `werkzeug.security` (both already available).

## Rules for implementation

- No SQLAlchemy or ORMs
- Parameterised queries only — no string formatting in SQL
- Passwords hashed with `werkzeug.security.generate_password_hash`
- Use CSS variables — never hardcode hex values
- All templates extend `base.html`
- Validate all inputs server-side (never trust client-side only)
- Enforce unique email constraint — handle gracefully with user-facing error
- Use Flask `flash()` messages for success and error feedback
- Redirect to `/login` after successful registration

## Definition of Done

- [ ] Visiting `/register` shows a styled registration form
- [ ] Submitting empty fields shows inline validation errors
- [ ] Submitting mismatched passwords shows an error
- [ ] Submitting a duplicate email shows an error
- [ ] Submitting valid data creates a new user in the database
- [ ] Successful registration redirects to `/login`
- [ ] Success flash message is visible on the login page
- [ ] Registered user can log in with the chosen credentials
