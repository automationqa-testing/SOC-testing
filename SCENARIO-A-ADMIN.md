# Scenario A on SOC-testing (org admin required)

Testable counts merged PRs into the **GitHub default branch only**.

- **`main`** has [merged PR #1](https://github.com/automationqa-testing/SOC-testing/pull/1) forever in GitHub → always **Scenario B** (score **0**), not **N/A**.
- **`TP-6713-SOC-1`** has **zero** merged PRs as base → **Scenario A** once it is the default branch.

## Admin one-time fix (automationqa-testing/SOC-testing)

```bash
gh api -X PATCH repos/automationqa-testing/SOC-testing -f default_branch=TP-6713-SOC-1
```

Then in Testable: re-sync repo, scan branch **`TP-6713-SOC-1`**.

**PASS:** Change Control **N/A**. **FAIL:** **100** or **PASS**.

## Link after admin change

https://github.com/automationqa-testing/SOC-testing/tree/TP-6713-SOC-1

Without admin access, use the personal fixture repo documented in `RETEST-TP-6713.md`.