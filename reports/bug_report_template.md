# Bug Report

**ID:** BUG-001  
**Date:** YYYY-MM-DD  
**Reporter:** Naveed Ahmed  
**Severity:** P0 / P1 / P2 / P3  
**Status:** Open

---

## Summary
_One-line description of the bug._

## Environment
- OS: Ubuntu 22.04 / Windows 11
- Browser: Chromium 126 (headless)
- Python: 3.12
- Test suite version: 1.0

## Steps to Reproduce
1. 
2. 
3. 

## Expected Result
_What should happen._

## Actual Result
_What actually happens._

## Evidence
- Screenshot / video: `reports/screenshots/bug-001.png`
- Failing test: `tests/ui/test_login_ui.py::test_successful_login`
- Error log:
```
paste stack trace or error message here
```

## Root Cause (if known)
_Brief analysis._

## Suggested Fix
_Optional — include only if obvious._

---

## Example: Filled Bug Report

**ID:** BUG-002  
**Date:** 2026-06-21  
**Reporter:** Naveed Ahmed  
**Severity:** P1 — High  
**Status:** Open

### Summary
Valid credentials rejected on login — returns error flash instead of redirecting to /secure.

### Steps to Reproduce
1. Navigate to https://the-internet.herokuapp.com/login
2. Enter username: `tomsmith`, password: `SuperSecretPassword!`
3. Click the Login button

### Expected Result
Redirect to `/secure` with a green success flash message.

### Actual Result
Stays on `/login`, shows red error flash: "Your username is invalid!"

### Evidence
- Failing test: `tests/ui/test_login_ui.py::test_successful_login`
- Error: `AssertionError: Locator expected to have URL .../secure`

### Root Cause
Likely a server-side session mismatch or credentials rotated on the demo server.

### Suggested Fix
Verify demo site credentials are still valid; if changed, update test fixture.
