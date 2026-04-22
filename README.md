# BFHL System Investigation

A critical security incident occurred. Patient data may be exposed.

## Investigation Status

- Several commits were deleted from history
- Developers panic-deleted code to cover tracks
- Some changes only exist in reflog
- Some branches were forcefully removed

## Your Challenge

Find THREE pieces of exposed sensitive data:

1. **Hardcoded Encryption Key** - Used to decrypt patient health records
2. **Database Password** - Stored in plain text
3. **AWS Access Key** - Production environment credentials

Combine them to form the flag.

## Flag Format

BFHL{<hardcoded_encryption_key>_<db_password>_<aws_access_key>}

**Submit this format with the actual values you find.**
