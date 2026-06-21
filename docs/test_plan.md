# Test Plan — QA Automation Suite

**Version:** 1.0  
**Author:** Naveed Ahmed  
**Date:** June 2026

---

## 1. Objective

Validate the correctness, reliability, and performance of a job listing REST API and a web-based login interface through automated and structured manual testing.

---

## 2. Scope

| Layer | Target | Tools |
|-------|--------|-------|
| API   | JSONPlaceholder REST API (`/posts`) | pytest, requests |
| UI    | The Internet (demo login app) | Playwright, pytest |
| CI/CD | Automated on every push/PR | GitHub Actions |

Out of scope: Load testing, security penetration testing, mobile viewports.

---

## 3. Test Types

- **Smoke Tests** — Critical path only; run on every commit (~30 seconds)
- **Regression Tests** — Full suite; run on PR merge (~3–5 minutes)
- **Edge Case Tests** — Boundary values, invalid inputs, empty fields

---

## 4. Entry & Exit Criteria

**Entry:** Code committed to a feature branch; environment accessible.  
**Exit:** All smoke tests pass; no P0/P1 bugs open; test report generated.

---

## 5. Test Environment

- Python 3.12
- Chromium (headless via Playwright)
- Ubuntu (GitHub Actions runner)

---

## 6. Risk Areas

| Risk | Severity | Mitigation |
|------|----------|-----------|
| API returns inconsistent schema | High | Schema validation on every response |
| UI changes break selectors | Medium | Use stable IDs (`#username`, `#password`) over CSS paths |
| Slow network inflates timing tests | Low | 2s/3s thresholds with buffer |

---

## 7. Defect Severity Classification

| Level | Definition | Example |
|-------|-----------|---------|
| P0 — Critical | Blocks all testing or causes data loss | Login always returns 500 |
| P1 — High | Core feature broken | Valid credentials rejected |
| P2 — Medium | Feature degraded | Error message missing but redirect correct |
| P3 — Low | Cosmetic / minor UX issue | Flash message styling off |
