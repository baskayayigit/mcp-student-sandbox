# Security Issue: Hard-coded Secret in Repository

## Summary

The original `secret_leak.py` stored an AWS-style secret directly in source code and printed it during runtime.

## Risk

- Secrets committed to a repository can be exposed permanently through git history
- Printing secrets to logs or console output increases accidental disclosure risk
- Hard-coded credentials make rotation and environment separation difficult

## Recommended Fix

- Remove the hard-coded secret from source control
- Read the secret from an environment variable such as `AWS_SECRET_KEY`
- Mask sensitive values in logs and output
- Rotate any real credential that may already have been committed
