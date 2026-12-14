# TP-6713 retest — SOC-testing only

## SOC-1 (bug: was 100 when nothing to measure)

1. Confirm GitHub **default branch** is **`TP-6713-SOC-1`** (zero merged PRs into that branch).
2. Connect `automationqa-testing/SOC-testing` on dev, scan **`TP-6713-SOC-1`**.
3. **PASS:** Change Control Verification = **N/A**. **FAIL:** **100** or **PASS**.

## SOC-2 (positive)

1. Set GitHub **default branch** to **`main`**.
2. Scan **`main`** (merged PR #1, no approval).
3. **PASS:** score **0**. **FAIL:** N/A or 100.