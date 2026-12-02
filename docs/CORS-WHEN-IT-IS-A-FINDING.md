# CORS: when a misconfiguration is a real finding

Educational write-up. It describes the general rule and contains no real target.

## The common mistake

Seeing `Access-Control-Allow-Origin` reflect an arbitrary `Origin` header is not a finding by itself. Programs often close such reports as informational. The header only matters when it lets another website read a response that the victim's browser fetched with the victim's credentials.

## Three conditions for impact

1. The server allows the attacker's origin, either by reflecting it or by a weak check.
2. The server sends `Access-Control-Allow-Credentials: true`.
3. The endpoint returns something sensitive for a logged-in user (profile data, tokens, personal data, account details).

If any condition is missing, the report is weak.

## Cases

| Response | Risk |
|---|---|
| Reflects any origin, with credentials, on a sensitive endpoint | Real finding |
| Suffix or regex check that accepts lookalike domains, with credentials | Real finding if the endpoint is sensitive |
| `Access-Control-Allow-Origin: *` with no credentials | Normal for public data |
| `*` together with `Allow-Credentials: true` | Browsers reject it, so it is not exploitable this way |
| Reflects origin but no credentials, and the data is public | Informational |
| Allows `null` origin with credentials | Worth checking: sandboxed pages can send `Origin: null` |

The lab in [`labs/test_cors_policy.py`](../labs/test_cors_policy.py) runs these cases against small policy functions.

## What to show in a report

- The request with your own `Origin` value and the response headers.
- That the endpoint returns data tied to your logged-in test account.
- A minimal proof that a page on a different origin can read that data, using your own account only.
- The impact in one sentence, in terms of the data exposed.

Do not include other users' data. Do not claim impact you did not demonstrate.

## Defensive checklist

- Use an exact allowlist of origins, not reflection and not suffix checks.
- Add `Vary: Origin` when the response depends on the origin.
- Send `Allow-Credentials: true` only where needed.
- Keep sensitive endpoints off permissive policies.
- Do not rely on CORS as an authentication control. It only controls which pages can read a response in a browser.
