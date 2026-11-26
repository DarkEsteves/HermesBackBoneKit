# Optional security layers

> **Nothing here is mandatory.** These layers are used only if the person ticks them in the profile. The kit **contains no repositories, binaries or packaged tools** — only the criteria. The AI verifies the source, downloads, validates and installs after approval.

## Why they exist

Third-party code is not our code. Before running or installing, there are two questions: *what is this?* and *what does it do when it runs?*

- **RepoScanner** answers the first: static analysis, reputation and dependencies.
- **Quicksand** answers the second: it runs the code in a disposable VM, with no real credentials.

**Flow:** `RepoScanner` → report findings → **explicit authorisation** → `Quicksand` → real system.  
The scanner verdict informs the decision; it is neither authorisation nor an automatic veto. Even with `SAFE`, the AI reports the findings and does not install without authorisation.

---

## RepoScanner

**What it is:** a set of tools that analyse a repository before it reaches the PC — metadata, secrets, CVEs, malicious-code patterns and maintenance signals.

| Tool | What it does |
|---|---|
| **OpenSSF Scorecard** | Project health: branch protection, CI, releases, security practices. |
| **TruffleHog** | Secrets already exposed in commits. |
| **Gitleaks** | Secrets and keys in code and history. |
| **Semgrep** | SAST: insecure code patterns. |
| **GuardDog** | Malicious PyPI/npm packages, including install scripts. |
| **OSV-Scanner** | Known CVEs in dependencies. |
| **Grype** | Vulnerabilities in images and filesystems. |
| **Syft** | Generates the SBOM that Grype consumes. |

**Verdicts:** `SAFE` · `REVIEW NEEDED` · `DO NOT INSTALL`.

**Usage rules**

- Confirm the canonical owner/repo through the GitHub API before cloning; if it does not resolve, stop instead of guessing a similar fork.
- Save `SECURITY_SCAN.md` at the clone root with URL, exact commit, verdict, per-tool counts, limitations and decision.
- **`DO NOT INSTALL` is not just a low score:** read the warnings. Hobby repos and docs-only repos are often penalised for missing CI/licence, not malicious code.
- Separate CVEs in the code, in dependencies and in examples. Many CVEs with clean SAST point to outdated dependencies.
- A clean grep is not a verdict: report *"I found nothing"*, never *"it is safe"*.

**Installation gotchas**

- `guarddog>=3.0` depends on `nono-py`, which only ships macOS/Linux wheels and fails to compile on Windows. Use **`guarddog==2.7.1`**.
- Grype leaves orphan `grype-db-download*` folders of several GB. Set `GRYPE_DB_CACHE_DIR` to the **`db`** folder, not the cache root.
- Confirm phases 2 and 3 ran; exit code `0` with `Clone failed` in the output is a partial scan, not a clean result.

---

## Quicksand

**What it is:** a disposable QEMU VM for running new code before the real system. The VM disappears when the test ends.

**Important limit:** Quicksand runs **Linux only** (Alpine/Ubuntu). A Windows payload — `.bat`, `.ps1`, `.exe`, `.msi` — **does not run here**. That needs Windows Sandbox, which is not enabled by default.

**Usage rules**

- Always declare `accel=None` on hosts with VBS/Hyper-V enabled: otherwise QEMU dies with `WHPX: Failed to get performance monitoring features`. The "No space left on device" message is misleading; it is not disk space.
- Declare `NetworkMode` explicitly. `NONE` for offline tests, `FULL` when the test needs network.
- Test the needed capability right after boot. Alpine (BusyBox) images do not include `getent`, `git` or `node`.
- If the VM has no network, pre-download artefacts on the host and transfer them in Base64 blocks of up to 24 KiB, with SHA-256 verified inside the VM.
- Derive the VM parent directory with `target.rsplit("/", 1)[0]`, not `Path(target).parent` — on Windows this produces `\\` and `mkdir` fails.
- Fail closed: start with `set -e` and check every `exit_code`.
- The VM is disposable. Use `save()` only if persistence is needed; destroy it at the end.

---

## GitHub star rule

- When **cloning or downloading** a repo, the AI stars the canonical repository with authenticated `gh`. The authors deserve it.
- **No clone/download, no star.** Do not star merely for reading, searching or visiting.
- A star is **never removed**, except for a special reason decided by the person.
- Always confirm: `gh api -i /user/starred/<owner>/<repo>` returns **HTTP 204** when starred. The `PUT` returns an empty body and proves nothing by itself.
- If `PUT` returns a one-off 5xx, retry once before reporting failure — it is often transient API trouble, not authentication.
- Record every star in `DECISIONS.md` (the "Stars given" table).

---

## Optional repo catalog

All URLs below were verified through the GitHub API in November 2026: they exist, are active and their licence is listed. **None ships inside the kit.** The AI downloads only the ones the person chooses, and only after the scan and authorisation.

| Repo | What it does | Licence | Note |
|---|---|---|---|
| [`gitleaks/gitleaks`](https://github.com/gitleaks/gitleaks) | Secrets in code and history | MIT | Light and fast |
| [`trufflesecurity/trufflehog`](https://github.com/trufflesecurity/trufflehog) | Live secrets in commits | AGPL-3.0 | **Check the licence** |
| [`semgrep/semgrep`](https://github.com/semgrep/semgrep) | SAST, insecure code patterns | LGPL-2.1 | Configurable rules |
| [`anchore/grype`](https://github.com/anchore/grype) | CVEs in images and filesystems | Apache-2.0 | See cache gotcha |
| [`anchore/syft`](https://github.com/anchore/syft) | SBOM, dependency inventory | Apache-2.0 | Complements Grype |
| [`google/osv-scanner`](https://github.com/google/osv-scanner) | CVEs through the OSV database | Apache-2.0 | Single binary |
| [`ossf/scorecard`](https://github.com/ossf/scorecard) | Project health and practices | Apache-2.0 | Needs authenticated `gh` |
| [`DataDog/guarddog`](https://github.com/DataDog/guarddog) | Malicious PyPI/npm packages | Apache-2.0 | Pin **2.7.1** on Windows |
| [`aquasecurity/trivy`](https://github.com/aquasecurity/trivy) | Containers, IaC and dependencies | Apache-2.0 | Grype alternative |
| [`bridgecrewio/checkov`](https://github.com/bridgecrewio/checkov) | IaC and cloud configuration | Apache-2.0 | Only with IaC |
| [`microsoft/quicksand`](https://github.com/microsoft/quicksand) | Disposable QEMU sandbox | MIT | Linux only, `accel=None` |

> `trufflehog` is AGPL-3.0 and `semgrep` is LGPL-2.1: the AI must explain the difference between using the tool locally and redistributing it before installing.
