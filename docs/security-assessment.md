# Security Assessment

## 1. Python Dependency Scan

**Tool:** pip-audit

**Command:**
```bash
pip-audit
```

**Result:** No known vulnerabilities found in the installed Python dependencies.

## 2. Container Image Scan

**Tool:** Trivy 0.77.0

**Image:** edxso-devsecops-api:latest

**Base OS:** Debian 13.8

**Command:**
```bash
sudo trivy image --severity HIGH,CRITICAL edxso-devsecops-api:latest
```

### Initial Findings
- 53 HIGH Debian OS package findings.
- 1 HIGH setuptools finding reported by Trivy.
- 0 CRITICAL findings.

## 3. Remediation

- Updated operating system packages during Docker image build using apt-get upgrade.
- Upgraded setuptools to version 84.2.1.
- Verified the installed setuptools version inside the final container.
- Verified that only the setuptools 84.2.1 dist-info directory exists.

## 4. Remaining Findings and Scanner Discrepancy

Trivy's SBOM analysis continues to report setuptools 70.3.0, although the final container reports setuptools 84.2.1. This is recorded as a scanner/SBOM discrepancy requiring further investigation.

The OS scan still reports 53 HIGH findings and 0 CRITICAL findings. Some findings have no fixed version listed, while others are marked fix_deferred.

These findings have not been suppressed or represented as resolved.

## 5. Limitations

- pip-audit checks known vulnerabilities in Python packages.
- Trivy checks known vulnerabilities in container operating-system and application packages.
- Scanner results depend on the vulnerability database available at scan time.
- These scans do not constitute a complete penetration test or guarantee that the application is secure.
