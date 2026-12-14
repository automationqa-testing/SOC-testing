# SOC-testing — TP-6713 change control fixtures

Repository for [TP-6713](https://testable.atlassian.net/browse/TP-6713): SOC 2 **Change Control Verification** (`github_branch_protection`).

**Important:** Testable counts merged pull requests into the repo’s **GitHub default branch**, not the branch label you scan.

## Current setup (default branch = `TP-6713-SOC-1`)

| Retest | GitHub default branch | Scan branch in Testable | Expected Change Control row |
|--------|----------------------|-------------------------|----------------------------|
| **SOC-1** (zero merged PRs → N/A) | **`TP-6713-SOC-1`** | **`TP-6713-SOC-1`** | **N/A** — not 100 / PASS |
| **SOC-2** (unreviewed merge → 0) | **`main`** (PR #1 merged, no review) | **`main`** or `TP-6713-SOC-2` | Score **0** — not N/A |

`main` permanently has [merged PR #1](https://github.com/automationqa-testing/SOC-testing/pull/1). Use default **`TP-6713-SOC-1`** for SOC-1.

### Switch default branch (org admin or repo admin)

**SOC-1 retest:**

```bash
gh api -X PATCH repos/automationqa-testing/SOC-testing -f default_branch=TP-6713-SOC-1
```

Re-sync the repo in Testable, scan **`TP-6713-SOC-1`**, gate → **Change Control Verification** → **N/A**.

**SOC-2 retest:**

```bash
gh api -X PATCH repos/automationqa-testing/SOC-testing -f default_branch=main
```

Scan **`main`**, gate → **Change Control Verification** → **0**.

## Project files

Python layout (`pyproject.toml`, `.python-version`, `app/`, `tests/`) so coverage preview detects language, build type, version, and project type.