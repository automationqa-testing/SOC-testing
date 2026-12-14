# SOC-testing — TP-6713 change control fixtures

Repository for [TP-6713](https://testable.atlassian.net/browse/TP-6713): SOC 2 **Change Control Verification** (`github_branch_protection`).

| Branch | White Box scan | Expected gate row |
|--------|----------------|-------------------|
| **TP-6713-SOC-1** | SOC-1 (no merged PRs on `main`) | Change control **N/A** (not 100 / PASS) |
| **TP-6713-SOC-2** | SOC-2 (after unreviewed merge to `main`) | Change control score **0** (not N/A, not 100) |

GitHub counts merged pull requests into **`main`** only.

## SOC-1

1. Ensure `main` has **no merged** pull requests.
2. Scan branch **`TP-6713-SOC-1`**.

## SOC-2

1. Merge **`TP-6713-SOC-2` → `main`** without a non-author Approved review:

   ```bash
   gh pr create --repo automationqa-testing/SOC-testing --base main --head TP-6713-SOC-2 --title "TP-6713 SOC-2 fixture" --body "unreviewed QA merge"
   gh pr merge 1 --repo automationqa-testing/SOC-testing --merge
   ```

2. Scan **`TP-6713-SOC-2`** or **`main`**.

Run SOC-1 before the merge; after the merge this repo no longer satisfies SOC-1.