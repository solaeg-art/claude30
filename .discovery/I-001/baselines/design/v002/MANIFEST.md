# Bundle design v002

Initiative: I-001
Type: design
Version: v002
Frozen: 2026-11-28T22:08:15Z
Parent-requirements: v011 sha256:859793a829779da58821b376ce561aa6c9ff2b7013b50011ee227adb26a72814
Previous: v001 sha256:40818eb523d6b9428e7cc59ddb8cc3e3a329f4b0a5d8cdaeedf001980edbe9e1

| Path | SHA-256 |
| --- | --- |
| artifacts/03-options.md | 1c22a0ddcd98e85956e794a3f53581f5318b6545ad73a2cb818f43fdaa9dd498 |
| artifacts/04-system-design.md | be7dd8e3f56c58c958f88c5032f85e47dbf3406fb4efd314a4c43f06be052fb7 |
| artifacts/05-data-and-risk.md | b5fc0b91b8c6a429eaaec04b67b6b9c60fef3547e4799f67d3b47dfecc6ffe0a |
| artifacts/adr/ADR-001.md | ff46c124918c09374180a7cbea0b2475d47db8de4cfbc814541dc8949c9df69f |
| artifacts/adr/ADR-002.md | 589456621b1f10d2e264658725bde34b25779fbd4ef413b5e9cd9001489e4a79 |
| artifacts/adr/ADR-003.md | a31c52e3ef37bd98aa0bbccc15d00884f44a83dd69c8af177f02ef0cff476aa3 |
| artifacts/adr/ADR-004.md | 69c539a807c002be6ad5a267a28ef8095905e1ba63cb83438145160d6a87e81c |
| artifacts/adr/ADR-005.md | d812184f489bedae8f8fa39ed9a6d7c3806dec20809f1d37f3050dd9c862f6c3 |
| artifacts/adr/ADR-006.md | 26f6d6e74036476fd51c8300e52c2f23d4c821fb34963539fa7f6d864e03e17b |
| artifacts/adr/ADR-007.md | bdede7984927a34b6df9e3754ef11070f0dc6fd3d777520331472f5058464908 |
| artifacts/adr/ADR-008.md | c2b256a08960610365bda39c709d393c3edbe7253f61065712fae2af80b75dea |
| artifacts/adr/ADR-009.md | e5654740ae8a8c7faca557b615e30639ff12d162762eac61d386ef39d09a7a02 |
| artifacts/adr/ADR-010.md | 406ed691cb7631d0b4c67db80197b8f8bd6267ad320c7632bbb62175332fb4df |
| artifacts/adr/ADR-011.md | 234c4fbb8a4f8cdc8bc246092d6c38bfc002444e575638ba9b5cc78803385512 |
| artifacts/decisions/DEC-001.md | 0810aa9df7bf2736659645aba2fc53b04d88cfbaa9bbf123fe77ce702d46be55 |
| artifacts/decisions/DEC-002.md | 2d21f1a3a7b3594bfb0d96ee07b21bc8066931f89c4f7e1b4f11327323fb75ed |
| artifacts/decisions/DEC-003.md | 03ece476fdd7c0172c4f48e35db60b06fcf6f300b564c330cea86da5c775e1a2 |
| artifacts/decisions/DEC-004.md | 40d88b3f7df71380667503bb817c78bc3a81b2d68abc42f7847ce12d36730ec0 |
| artifacts/decisions/DEC-005.md | 082bb3d01eee639237a976dc1827c3f6f3c1820652718f90ea90758e0da03417 |
| artifacts/decisions/DEC-006.md | 24a4a653f54ef8ef50647001600acad2a3d5a111fd527476db5c44433e14ad9b |
| artifacts/decisions/DEC-007.md | 0a387e8e6266c19b567fc912cf3e77f83c75d2060055ca98d85ec2f226920a01 |
| artifacts/decisions/DEC-008.md | 98122327009e7994d704f5e0b8986bc8dce8b1f531a4816d0ed072b19026e9df |
| artifacts/decisions/DEC-009.md | f0d2d80bc7b6a51848d8a4746d0a6d2207c5079092a72d57f2fff6f79694cf20 |
| artifacts/decisions/DEC-010.md | 9a75f615d2bd504d9da27a6778877ffe9dea4dac819174c1288e62712c8afea2 |
| artifacts/evidence/SRC-001.md | b3eadab3d798cab9ab6e994499bf461f5e0ef72fe4dc0e679e77077dd17d229a |
| artifacts/evidence/SRC-005.md | ef7f439e609c515505cf7bbe3e1a28949c451ae0a08519abc95b2482dfe76e0d |
| artifacts/evidence/SRC-009.md | 5214628b2e3cfa83148aad565b04d10442f27b6a5c08decbd73bc09396dc23db |
| artifacts/evidence/SRC-012.md | 338e0061906d6d11a07436d92519d47f84e05306c44af54610577b9307570925 |
| artifacts/evidence/SRC-020.md | 50940fd379b3fd8e32487349d8b751913578ee86bf93494b81bc436f1d79a051 |
| artifacts/evidence/SRC-022.md | 9dbd3442b1d019d18a12fd7492978387ee367770148cd832a9e4577dc73d7ca7 |
| artifacts/evidence/SRC-025.md | 1650306da3823cc4247990113eac6c2b590f189da92d80c55435e4bce469e300 |
| artifacts/evidence/SRC-031.md | f1a5bac3ea295c4f3ff5749d4edb98ff1cba2cee2a362249b4b5adcc9c30b25c |
| artifacts/evidence/SRC-032.md | 51ad378cd95fd22fb1a19c2d16ed58d150acbc3ac11b97788efc15be43ee8d3b |
| artifacts/evidence/SRC-036.md | 3260de2967418f8cb35c2b5c156a32f7d5295f61b4eb4ed7ab4d22f4e5dbf411 |
| artifacts/evidence/SRC-043.md | 5bd0794ff496353095ec4a462f144da9871884ece665570b534f2285c8ec27fa |
| artifacts/evidence/SRC-044.md | fe91e4a8f9ec3c83919788d1c8baa96d5b66ab2056dd021217c0a44e131c50f4 |
| artifacts/evidence/SRC-045.md | c58ad5190d3744016787f0e16fa31fab9d327db774a7f364ff65eff8e2a1197b |
