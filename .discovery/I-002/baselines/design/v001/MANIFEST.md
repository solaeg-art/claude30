# Bundle design v001

Initiative: I-002
Type: design
Version: v001
Frozen: 2026-12-01T18:08:46Z
Parent-requirements: v012 sha256:e4247b602d1fe8c577638dadef2d96931ffaf100fb3d6664a5b322f2f6305ef9
Previous: none

| Path | SHA-256 |
| --- | --- |
| artifacts/03-options.md | a267a5df9d3d868ebcaf6663b303d5d59eaa2a7d8d23cda555fb8ddb4587c151 |
| artifacts/04-system-design.md | ea152f6ba912a6d2efdc61bd01c37343f82cd0973c224ea93194c92db90d7bff |
| artifacts/05-data-and-risk.md | 3a85551c95a59f7502b98de78f4d93363f90fce7ca9ee09a15f7b2d54419a308 |
| artifacts/adr/ADR-001.md | c174c2d0e674a0850ebe028174a98772cf8b51925748dd155473ccfb2f846f16 |
| artifacts/adr/ADR-002.md | 348fd5605ac43658ae50f60a85d8277d3d48e635afb33f63419582c1a5a89eaf |
| artifacts/adr/ADR-003.md | b92d0d14c7d2159f7f60c596b20c51983c6f0827d7ec5cf90457274672c43a02 |
| artifacts/adr/ADR-004.md | 5c65addcdce844a8b740422f3f4b29d9532fe004d5742f12c278738482e18ccd |
| artifacts/adr/ADR-005.md | a3189bcceb2d8083b08ada83fdc5e1e4db7304da99693bc8c980f4804e01c3f2 |
| artifacts/adr/ADR-006.md | 6da3364f866c644a01ec1f8caeab3c1694c0d4fb6288171576bd8679488b7c56 |
| artifacts/adr/ADR-007.md | 6d222fa7877cac3287bb1fcf35a3f7e6dde83f03c47a4db344427cdaee67d0c1 |
| artifacts/adr/ADR-008.md | e74005ffdee010b9a3c73254d9d67e9d08d746e77db452c49488602f2c5688e3 |
| artifacts/adr/ADR-009.md | 7f86d2348343e069de9e337d78178c2f90a9b489b97d3a65a33ad7547a24ae2a |
| artifacts/adr/ADR-010.md | e18bed37cb7e0155402b639ddbeba8c342bda2c3be3211aefa388ba4be0b63f1 |
| artifacts/adr/ADR-011.md | eea96de81ccf525fb914f1ce1c2b0328c5b2dbda6441471feeb3008a66d724bf |
| artifacts/adr/ADR-012.md | 05d5f9b8853108f7a2a0ce173d220791b272fd9005b8caa2407decef9b6cd2c9 |
| artifacts/adr/ADR-013.md | 280fe282f5c74177d9f848b6354d6c1879ee7c380e5480a3259ccf73dad8a20c |
| artifacts/adr/ADR-014.md | 1bd26fa994574f6db4d22cfff63362094b70e8402d33ec93757d1eca1948deb0 |
| artifacts/decisions/DEC-001.md | b248684b8dab41616972c42b26f4d924c680e93c47d7e5b1a46645b98b722864 |
| artifacts/decisions/DEC-002.md | 609fd4b3779c09a609129c8fa549969c3fe45b206a8e46e5a7cfa1020b41424d |
| artifacts/decisions/DEC-003.md | bafdc455b15a00f1458fc15081afb52edf270543bfbf4a918ea94f50b042fd7f |
| artifacts/decisions/DEC-004.md | b47b06cf1ce550d441daf6e2ce6c9563dc50953aeaf191defecbf2c9f3585ae7 |
| artifacts/decisions/DEC-005.md | 753b5ce846751bcd5f212614f3c462eb1bbc4252537b86684bb7ff5981d4e4cf |
| artifacts/decisions/DEC-006.md | d44e482f0e5c8004ddc1101cf8796543748bc30dfdf2593d44ab6410ad5d4fe6 |
| artifacts/decisions/DEC-007.md | 43ab406e7e85c7217353d830ffbe1e3fb60428edbad149e05bd3d285c8d831d7 |
| artifacts/decisions/DEC-008.md | 8cdcd098237bcfcaf4de71bf68062c943b558c4d34087cff977dc43641c96486 |
| artifacts/decisions/DEC-009.md | 3ddb3b482bc774009f177d30b930ca660570c5841373608e1f387448e4d340be |
| artifacts/decisions/DEC-010.md | 14e4dc993ed5f68f3c27abf8c33916f34138688f7a4b332657f4e17ced1dcb27 |
| artifacts/decisions/DEC-011.md | 56b903b0c60310743a128522c9fd919747790bc324f6fde204016788754c3730 |
| artifacts/decisions/DEC-012.md | 6a7b95b0920a325716f995b7a93e0906544e20e6697906a53f5e04a9d2eb8f19 |
| artifacts/decisions/DEC-013.md | 84887d0626fd12e99d7468684f331de3bada9cbbaaaa85d296a2920569e731f0 |
| artifacts/decisions/DEC-014.md | 41cf813e4bb82bdea1e5ee533d8dc5fefa1c56bc0854d851cd0d84d53d9f28a1 |
| artifacts/decisions/DEC-015.md | 7dc377bdced3a4ff40e0fbe5925de2fba034488524027de1849cf515e552c3c0 |
| artifacts/decisions/DEC-016.md | f122a905112c0873aa20a362a00ccda83f36b9e6a1e7c416abec45a2a8199417 |
| artifacts/decisions/DEC-017.md | 991e47547094f059b409b123d0c55bfcc843ebf58e96b188e7eb919497a7e174 |
| artifacts/evidence/SRC-001.md | 7a5e1052c06d735e4401eb38dda7508b4fd3707783d0530941f0ec9058281fb6 |
| artifacts/evidence/SRC-006.md | 76788e18020f71af4010c0a3681f23d538d2a5ec42aff68823df3f22fa1e4a43 |
| artifacts/evidence/SRC-008.md | bb9859f8032825fe29505c3082f500fe5e33e50b163c0060baddf95d54f58443 |
| artifacts/evidence/SRC-012.md | 8ee6f82a5150884d86ce3d4cfa5b0bc65cae2742e1b294caa80cf56724669a2e |
| artifacts/evidence/SRC-015.md | ab6fc91370d7ab4e8acc39b832aa49f11aad8eb766ed50f511e97f1173f561f9 |
| artifacts/evidence/SRC-032.md | 2048704d619eb4bd63bfd80eb05b71fc8be4635b877ced190460737798a7b59e |
| artifacts/evidence/SRC-033.md | b45fb54af57dd08db1a9543b526d5ac8afe084df819ecd556af3c9ef9de751bb |
| artifacts/evidence/SRC-034.md | f8b321516d382d28c7c1af003716aa34a2c379a04775636b35e0d918bf5ebffd |
| artifacts/evidence/SRC-037.md | 79b6104ffff0da7a17eda4c98df15a97029cb0b028d0d1104e6351a4d646f645 |
| artifacts/evidence/SRC-038.md | d8d5282f75356b94fb814d45cae94dfca8fc6d1db12dc2a8d33a39acd6d94c2f |
| artifacts/evidence/SRC-040.md | af315c01e9df0ecffb67a561538e20c1f5685dde6b139e4a4eb8b9cb2a9de4d0 |
| artifacts/evidence/SRC-041.md | ab2d1e363aa49ded2f3c9c88bffa40019271a39c928089b34463846a46f667f1 |
| artifacts/evidence/SRC-042.md | 45ce958d7816d09c9926be8c421821441a7e575c0d14b83ebc23e04b1b99382e |
| artifacts/evidence/SRC-052.md | 8215a5c2331ee2c8b99344a40545991e9bc4a87810c55780ad886fb7b7b30cc2 |
