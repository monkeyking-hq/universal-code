# Security Policy

The Universal Code is a set of ethical principles and supporting documentation. It is not executable software and does not process data, run agents, or expose runtime surfaces.

## Reporting a concern

If you believe there is a security-relevant issue with this repository itself (for example, compromised credentials, malicious content injected into the files, or a problem with the GitHub organization), please report it privately to:

**security@monkeyking.dev**

You may also open an issue in the repository if the concern does not require confidentiality.

## Signing key

The `UC-*.md` files (and this repository's `AGENTS.md` and `.hashseal.lock`) are sealed and signed with [HashSeal](https://hashseal.ai/) using a single SSH Ed25519 key, published in [`.hashseal/allowed_signers`](https://github.com/monkeyking-hq/universal-code/blob/main/.hashseal/allowed_signers):

```text
Principal:   monkey@monkeyking.dev
Type:        ED25519 (256-bit)
Fingerprint: SHA256:NZsnISQXjnHpnVsCyjj0TrXsAe7Z986fAJ49W4P2wX0
```

If you vendor the Code, copy `.hashseal/allowed_signers` alongside it, run `ssh-keygen -lf .hashseal/allowed_signers`, and compare the output with the fingerprint above **out-of-band** (for example, from a different network, device, or a copy you recorded earlier), so trust does not rest only on the files you downloaded. Do not trust the public key embedded inside a file's signature block; it is not a trust anchor. See [Verify your copy](GETTING-STARTED.md#verify-your-copy) for the full check.

Report a suspected key compromise or a fingerprint mismatch to **security@monkeyking.dev**.

## Scope

This policy covers only the contents and hosting of this repository.  
It does not cover downstream systems, agents, or applications that choose to implement or reference the Universal Code.

## Preferred contact

For sensitive reports, email **security@monkeyking.dev**.
