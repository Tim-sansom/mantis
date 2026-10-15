# mantis

## Commands

```bash
# Security scan
medusa scan .

# Quick scan (cached)
medusa scan . --quick

# Exclude directories
medusa scan . -e archive/ -e vendor/

# Install missing tools
medusa install --all
```

## Slash Commands

- `/medusa-scan` - Run security scan
- `/medusa-install` - Install security tools

## Security Standards

- All code must pass `medusa scan .` with no CRITICAL findings
- Fix HIGH severity issues before committing
- Run `medusa scan . --quick` after changes

## Configuration

File: `.medusa.yml`

```yaml
fail_on: high
exclude:
  paths:
    - node_modules/
    - .venv/
    - dist/
```

## Severity Levels

- CRITICAL: Fix immediately
- HIGH: Fix before commit
- MEDIUM: Should fix
- LOW/INFO: Optional

## Intelligent False Positive Handling

When MEDUSA reports issues, use AI judgment to triage:

### Likely False Positives (FPs)
- `subprocess` imports/calls in CLI tools, installers, or build scripts (B404/B603/B607)
- `shell=variable` where variable is not `True` (B602 triggers on any `shell=` keyword)
- `assert` statements in test files (B101) - standard pytest practice
- Secrets in `.env.example` files with placeholder values like `xxx`, `changeme`

### Real Issues to Fix
- Actual `shell=True` in subprocess with user input
- Real secrets/tokens (check entropy, not just pattern match)
- SQL string concatenation with variables
- `eval()`/`exec()` with any external input

### How to Handle FPs
1. **Project-wide**: Create/update `.bandit` config file with `skips:` list
2. **Per-file**: Only use `# nosec` comments as last resort, document why
3. **Exclude paths**: Add test fixtures, vendor code to `.medusa.yml` exclude

### Example .bandit Config
```yaml
# For CLI tools that legitimately use subprocess
skips:
  - B404  # import subprocess
  - B603  # subprocess without shell
  - B607  # partial executable path
  - B101  # assert in tests
```

After handling FPs, re-run `medusa scan .` to verify reduction.

## Do Not

- Do not commit code with CRITICAL security findings
- Do not disable security scanners without documenting why
- Do not ignore HIGH severity issues in PRs
- Do not blindly add `# nosec` - understand each finding first

## Troubleshooting

- Missing tools: `medusa install --all`
- False positives: Create `.bandit` config or add to `.medusa.yml` exclude
- Exclude directories: `medusa scan . -e archive/ -e vendor/`
- Slow scans: Use `medusa scan . --quick`
