# Public Repository Data-Handling Standard

- **Policy addendum:** POL-07 / Public Repository Exposure Boundary
- **Version:** 1.0.0
- **Status:** APPROVED — EFFECTIVE 2027-01-01
- **Applies to:** Every repository owned or operated by Telar Otragh Lab while its visibility is Public
- **Accountable owner:** Company Owner
- **Technical implementation:** Technical Authority / Repository Maintainers

## 1. Operating assumption

The Company Owner confirms that all company repositories are Public and that no company repository is Private. Public visibility is intentional and is not changed by this standard.

A Public repository exposes more than its default-branch source code. Treat the following as public:
- all reachable Git commits and branches;
- files, source maps, configuration examples, archives and backup/export bundles;
- Issues, pull requests, comments, discussions, labels and project-linked issue metadata;
- releases, assets, packages, Actions logs and artifacts where publicly accessible;
- workflow files and repository metadata.

A Private GitHub Project does not make linked Public-repository content private. Project visibility and repository visibility are separate controls.

## 2. Prohibited content

Never commit, publish, or place in a public Issue/PR/comment:
- passwords, API keys, access tokens, OAuth secrets, OTPs, private keys, signing keys, session cookies, database credentials or real .env files;
- personal data, private contact details, identity documents, payment data, customer account data or production exports;
- client-confidential contracts, proposals, pricing, internal requirements, private correspondence, credentials, security reports or non-public business information;
- private infrastructure endpoints, hostnames, IP allowlists, admin URLs, topology, backup locations, recovery procedures or operational details that increase attack surface;
- unapproved customer names, logos, case studies, screenshots or identifiable project details;
- real customer data in fixtures, tests, logs, screenshots, sample files or AI prompts.

Use synthetic data and placeholders. A client or product name may appear only where it is already public or the Company Owner has documented permission for that specific disclosure. Client contract confidentiality obligations always prevail.

## 3. Permitted content

Public repositories may contain:
- approved source code and public product documentation;
- sanitized architecture and API contracts;
- synthetic test data and non-sensitive .env.example placeholders;
- public-facing product descriptions and explicitly approved client references;
- sanitized Issues/PRs that describe engineering work without confidential context.

When internal or client-confidential context is needed, keep it in an access-controlled internal system. Link to it only through a non-sensitive reference; do not copy confidential details into the public repository.

## 4. Required controls before publication

Before a file, Issue, PR, release asset or workflow artifact is made public:
1. Confirm the repository and destination are intended to be Public.
2. Review the diff and metadata for secrets, personal data, client-confidential details and infrastructure exposure.
3. Check archives, backup bundles, generated files, source maps and artifacts separately; do not assume they are safe because source files are safe.
4. Use approved secret-scanning and dependency/security checks where available; investigate alerts before merge.
5. Use synthetic fixtures and sanitized logs/screenshots.
6. Record the reviewer and evidence for high-risk publication.

Repository maintainers must periodically review public Issues/PRs and all files that are not ordinary source or documentation, especially backups, archives, dumps and bundles.

## 5. Incident handling

If a secret or sensitive data is suspected to have been published:
1. Do not copy the secret value into a public Issue, PR, chat or log.
2. Preserve the affected URL, path, commit SHA, discovery time and evidence without redistributing the content.
3. For a confirmed credential exposure, revoke/rotate the credential immediately through the authorized owner/provider process; removing the file alone is insufficient.
4. Assess reachable Git history, forks, caches, artifacts, releases and external copies.
5. History rewriting, repository visibility changes, deletion of public assets and customer/regulator communication require a separate explicit owner-approved recovery and communication plan.
6. Record severity, exposure window, remediation, owner and verification in the restricted incident record. A public tracking Issue may contain only sanitized metadata.

## 6. Project and customer reporting

Company Portfolio and internal GitHub Projects should remain Private unless the Company Owner explicitly approves public visibility. This does not change the visibility of linked public repository Issues/PRs.

Customer status reports must be prepared from approved, sanitized evidence. Never give a customer access to an internal Project merely to show progress; use a reviewed report or a dedicated customer-facing surface with explicit access controls.

## 7. Exceptions and review

No exception may permit publication of credentials, restricted personal data or information prohibited by contract or law. Other exceptions require the Company Owner's written approval, exact scope, disclosure rationale, risk assessment, mitigation and expiry.

Review this standard quarterly and immediately after any repository visibility change, suspected exposure, material client-contract change or new publication workflow.

## 8. Adoption record

The four canonical repositories independently verified on 2027-01-01 are:
- telar-lab/engineering-system
- telar-lab/otragh
- telar-lab/hossein-mahdavi-services
- telar-lab/sania-elevator-platform

All returned visibility=public and private=false. The Company Owner confirms there are no Private company repositories.

Initial public-exposure review is tracked in Engineering System Issue #67. The 4.2 MB otragh-backup.bundle in the public Otragh repository is unverified pending content/history review; its presence is not by itself proof of a data leak.
