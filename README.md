# relational

Recursive DNS resolver inspired by NLnet Labs' **Unbound**. Built for iterative delegation resolution, caching, and low-overhead wire-protocol handling without dumping a full system spec into the overview.

## Unbound Reference Architecture

```text
Client / Stub
     │
     ▼
[ Listener ] ── UDP/TCP port 53 framing
     │
     ▼
[ Worker / Cache ] ── RRset cache, TTL expiry, negative replies
     │
     ├── cache hit ──▶ Response
     │
     └── cache miss
           │
           ▼
   [ Iterator ] ── root -> TLD -> authoritative delegation walk
           │
           ▼
   [ Validator ] ── DNSSEC chain & trust-anchor checks (planned)


```

  An OpenSource Recursive DNS resolver by [@insanekakarot](https://github.com/insanekakarot) & [@syedovaisuallah](https://github.com/SYEDOVAISULLAH)
  .
