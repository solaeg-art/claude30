# Bundle design v013

Initiative: I-002
Type: design
Version: v013
Frozen: 2026-12-11T17:31:44Z
Parent-requirements: v026 sha256:18ebe37a26c54b3a94bb2d859ed63db6f924f6ca21620acf99e66bd90a15478c
Previous: v012 sha256:dc5a3d34873edaadee7c9de5fa1bbe4c415ad6436e5f2d3f2bb1bcee566bf54b

| Path | SHA-256 |
| --- | --- |
| artifacts/03-options.md | ea993aa4dd78e1e574304bd9eb8b1069f09859119d41454337d0eb4a102efbc4 |
| artifacts/04-system-design.md | 47743c0989cf497423530f51d49b5e28abe01456dade7483c2457ae677bc1d59 |
| artifacts/05-data-and-risk.md | fa6604d6259258f6ab56b52dddd92a02d1ec3cfd167d59d1f31991de66c72ff6 |
| artifacts/adr/ADR-001.md | c174c2d0e674a0850ebe028174a98772cf8b51925748dd155473ccfb2f846f16 |
| artifacts/adr/ADR-002.md | 2111d006695068455d771e65d309fa7d99c7f8e1e9e9cb989eed0263a3031a8a |
| artifacts/adr/ADR-003.md | 4c77ac6ef73e6f1b9043e11b5585439eea7342140b1cb6c6edf1b18b959ee8c8 |
| artifacts/adr/ADR-004.md | a21f30d997258f6bdda820f14950ba2135bc9c427067b7c61e965ec200b1ee34 |
| artifacts/adr/ADR-005.md | c80798f5de943c211905d9bf2b1b834f651b401410b04fe737f7fa13727b0b4a |
| artifacts/adr/ADR-006.md | 770e012d6f9ef0fd4164211bf9ff44224ef726105f1840af6248fd32fcef7a78 |
| artifacts/adr/ADR-007.md | 59f045ad7e0f38edb89a6290b5e2f8395abcf07658a7886f8d29e284cece02dc |
| artifacts/adr/ADR-008.md | e74005ffdee010b9a3c73254d9d67e9d08d746e77db452c49488602f2c5688e3 |
| artifacts/adr/ADR-009.md | 5f190fee1ca2531011ca758ff22370e22178f5305750661810be1a5f2241914b |
| artifacts/adr/ADR-010.md | e18bed37cb7e0155402b639ddbeba8c342bda2c3be3211aefa388ba4be0b63f1 |
| artifacts/adr/ADR-011.md | e28f4aab024bfd1ee7724749fdd1ae9ed4d1715d4c2e3b1d090b660bff514e2c |
| artifacts/adr/ADR-012.md | 4cf98b8e24d771135ec22250fb75284f9686af27f5acf07f59b71cec24b8ed30 |
| artifacts/adr/ADR-013.md | 8f5cd63c388f14122987b440b4a42e0ffc8f01103ea6b89083f11858f2ecfc24 |
| artifacts/adr/ADR-014.md | c19b200ef61bde423db7eb0a8b91bcae577cf3878c78c50b609da1dd199680c0 |
| artifacts/adr/ADR-015.md | 7e85ef7a88ba13d5afb8498d29e04436c2118c3540000ec82e223e15f55d342a |
| artifacts/adr/ADR-016.md | 9a8cd4fbaec916bd6355dd36b24354ad1c392d75582a1c4f42a90e8d59ee8488 |
| artifacts/adr/ADR-017.md | 4a73cb8fa7d3cbfd3b28d5764328b2b47e5114335bf9b824e49d689327bf9312 |
| artifacts/adr/ADR-018.md | 335ae67a6ed92cf9214f3d6d966fcb652e9f942427f1b88fc9826da50ec428c9 |
| artifacts/adr/ADR-019.md | 9e512267ee8f197404988bccf30a9e7dbbe18422103637ee0e6a35d59c424288 |
| artifacts/adr/ADR-020.md | 017ee33fd9de3390fd8702ad0393b2c51ac9516360b8725f775fd11730516dcf |
| artifacts/adr/ADR-021.md | 687e205b149af83c27e208fcee814089851d0822396e8b5ee886f82842f2e470 |
| artifacts/adr/ADR-022.md | a096393126e90dd8b25163d46e59f2bac124f7d4ada54f21c062dac2ea0d9c62 |
| artifacts/adr/ADR-023.md | cf85e34e6c937c173d730f3e8104a5350e10a35a1c17d082958bed526060c103 |
| artifacts/adr/ADR-024.md | d8d83332605d4109b800cf790b34ca1f842f25a7584160c0cfdc5a6a57cb0d22 |
| artifacts/decisions/DEC-002.md | 609fd4b3779c09a609129c8fa549969c3fe45b206a8e46e5a7cfa1020b41424d |
| artifacts/decisions/DEC-003.md | bafdc455b15a00f1458fc15081afb52edf270543bfbf4a918ea94f50b042fd7f |
| artifacts/decisions/DEC-007.md | 43ab406e7e85c7217353d830ffbe1e3fb60428edbad149e05bd3d285c8d831d7 |
| artifacts/decisions/DEC-008.md | 8cdcd098237bcfcaf4de71bf68062c943b558c4d34087cff977dc43641c96486 |
| artifacts/decisions/DEC-010.md | 14e4dc993ed5f68f3c27abf8c33916f34138688f7a4b332657f4e17ced1dcb27 |
| artifacts/decisions/DEC-011.md | 56b903b0c60310743a128522c9fd919747790bc324f6fde204016788754c3730 |
| artifacts/decisions/DEC-012.md | 6a7b95b0920a325716f995b7a93e0906544e20e6697906a53f5e04a9d2eb8f19 |
| artifacts/decisions/DEC-014.md | 41cf813e4bb82bdea1e5ee533d8dc5fefa1c56bc0854d851cd0d84d53d9f28a1 |
| artifacts/decisions/DEC-015.md | 7dc377bdced3a4ff40e0fbe5925de2fba034488524027de1849cf515e552c3c0 |
| artifacts/decisions/DEC-016.md | f122a905112c0873aa20a362a00ccda83f36b9e6a1e7c416abec45a2a8199417 |
| artifacts/decisions/DEC-017.md | 991e47547094f059b409b123d0c55bfcc843ebf58e96b188e7eb919497a7e174 |
| artifacts/decisions/DEC-022.md | 5a5ffeab3c05139043f10ae0dab995bae2fe3a4c04b56684bf8b356ca478bc1e |
| artifacts/decisions/DEC-024.md | 5101b29a5e231c4f843dbfd427cb4b46774e6350d08f633f339d51e175e13695 |
| artifacts/decisions/DEC-025.md | 46c27aae57793a3f2c8f374ec6594c3715df972cc283a00fc8012377c48ab361 |
| artifacts/decisions/DEC-031.md | ed627acf4b4b32708a86ff234033cc2a221202d807325cd0461de0698e8187f0 |
| artifacts/decisions/DEC-032.md | 04bf9e735835f406da9bfdd2b0c925d79398dbb0b9176cc67dcd6c9c8fc70a35 |
| artifacts/decisions/DEC-033.md | d215a3e427efb5bdbde9b2c32d183f1546fc58c121e0cbab674bd07868439417 |
| artifacts/decisions/DEC-035.md | 7567117eead8a446afa579cf81780b8693628ec18337486b95119d4e0805fee0 |
| artifacts/decisions/DEC-036.md | 837ce4799c698b1caf0af1bdeb3f9ad4feca78ab3de40c30d78b10fcb7cff3a5 |
| artifacts/decisions/DEC-037.md | 6e657db7f68df42b3e9a807fa891de38ff3c05cb053906b1314a557437951fe4 |
| artifacts/decisions/DEC-038.md | 7dc76ab0b02c42e252d1c7f4fc21e644daf740c78b6ee3f149fc9fab5af7540d |
| artifacts/decisions/DEC-039.md | 33a7d7b50181e2cc84df55e6dd725aa0f58494f2f9eb7c3836bc483cdf698898 |
| artifacts/decisions/DEC-041.md | b8b172728ffab1e30462ce9ac7798d46c11301131a7d6cc22fc2eae1fdf22893 |
| artifacts/evidence/SRC-001.md | 7a5e1052c06d735e4401eb38dda7508b4fd3707783d0530941f0ec9058281fb6 |
| artifacts/evidence/SRC-032.md | 2048704d619eb4bd63bfd80eb05b71fc8be4635b877ced190460737798a7b59e |
| artifacts/evidence/SRC-037.md | 79b6104ffff0da7a17eda4c98df15a97029cb0b028d0d1104e6351a4d646f645 |
| artifacts/evidence/SRC-038.md | d8d5282f75356b94fb814d45cae94dfca8fc6d1db12dc2a8d33a39acd6d94c2f |
| artifacts/evidence/SRC-041.md | ab2d1e363aa49ded2f3c9c88bffa40019271a39c928089b34463846a46f667f1 |
| artifacts/evidence/SRC-053.md | 88aafead7ff88466fadd6897b29ed4973c223842d869abd9e4dd152bd463c2e5 |
| artifacts/evidence/SRC-054.md | 7a2bfd123ee35b29fdb5ba401b15f0654d6eb4e7992add01ff6448f302cf3741 |
| artifacts/evidence/SRC-055.md | 20a7f77a6aa05f31f154fac0282de3f51d68053d97da6743b783936c1f7ff10d |
| artifacts/evidence/SRC-056.md | d63c44642009752fb672559f241e70582e96141995249ed1a5c716db73d5be68 |
| artifacts/evidence/SRC-057.md | 973b0207a886668d2349fa0aec5d6bf2c1cbbfe92dc57d6c6b5d592ed99dba40 |
| artifacts/evidence/SRC-064.md | 1b11941d7e3291cea9adcebb40d17b924d00be1e9837a8d7b7a7f1254a7869d8 |
| artifacts/evidence/SRC-065.md | e1d0be9a514e99ee636d2f181a67a1710a05c17835de48ae51853ea663157150 |
| artifacts/evidence/SRC-066.md | 5b3e38ed0f425b1f93b594e582eb9512c9ba9408dd2f8313d7bc6b8013b5cbc3 |
