# Bundle design v002

Initiative: I-003
Type: design
Version: v002
Frozen: 2026-12-24T16:21:53Z
Parent-requirements: v013 sha256:dfe1fc0720445ac79c088f43e23a09d73e357bcffd3bbbc3d395a4b164d03855
Previous: v001 sha256:e9e01e0dc15ad635dc88a0bfdc484628cd607a567dc1b95b96ebc1e04eb94592

| Path | SHA-256 |
| --- | --- |
| artifacts/03-options.md | 1879615192a3bc2e192c2df95ed74bedf78253e37958d2ef61e46c2d32c893ca |
| artifacts/04-system-design.md | ee81f7e93d4a968a860d8c91418066c6a90c8c368b9563d97220bd3f895d9800 |
| artifacts/05-data-and-risk.md | 50efc1275c6b19c4d5e3410f9c2712507e75530ec8997bb470d8e2144807d4d4 |
| artifacts/adr/ADR-001.md | b4eb75b7d75677b9aaae450586301e263ccd19a1b8fddba419d2a86d5db9eb8b |
| artifacts/adr/ADR-002.md | ddde428678a3806688138d902f49e34aa3351eb8412dcf8527d5dd8c5bba7b26 |
| artifacts/adr/ADR-003.md | fa7124c7fcf4f8b45e7a9dff21d088bcac6d7aa26ed806898dc0cc351b7f3c53 |
| artifacts/adr/ADR-004.md | f839eef930cb68d0e16fcaf5379ef36dd62fb20941e19efbbb4558f319090495 |
| artifacts/adr/ADR-005.md | 172825d0d9662cd41ad105489900b759d9cc4ab1a0e88548159a81cb6b41253f |
| artifacts/adr/ADR-006.md | 3bc8b91962c28c60874f529cb7fca54c4e74fa1a2d3bc480f1824881a37d9174 |
| artifacts/adr/ADR-007.md | 5db20c9a546f3f55f569495a3b5b8205baa1e7c85b070b4adf9543dd0ae6e22f |
| artifacts/adr/ADR-008.md | c1025b6337ad82245208c8a2ef3c2599e2a8a5825c4f7bc8c5337db925ef2ae3 |
| artifacts/adr/ADR-009.md | 92d426f0037a3e85ea0156590a95c2a18508ddfc97aa8f4605a03f8aab433814 |
| artifacts/decisions/DEC-001.md | ff658135c4cd8a47f536b12000e43c2c42d14be1aac3976c8391068c1bf45719 |
| artifacts/decisions/DEC-002.md | 9da9eb331287fa021319c875427cb8d0c42841b6de53a296bf73be4602a4daf3 |
| artifacts/decisions/DEC-003.md | e2f208490af5bd6d0a262d6137084abf85f8b3dffeda3e33d629aca0d072da7f |
| artifacts/decisions/DEC-004.md | d1124997049b963b242f430db315b2ce4a4431f2f0471d78a47330339c3b5e13 |
| artifacts/decisions/DEC-005.md | 86b1b355f19334d8c7b0ed49545e994a707aae0cb33b1e06e44917df5dd1163c |
| artifacts/decisions/DEC-006.md | 34bc174f58352ce9445b93800214f3456b47dea950540ef16f25321641a8885f |
| artifacts/decisions/DEC-007.md | 3e9cbe00213a8da0503fb4cd147f93dcf17a4a45a31cd08e07fb2a6c9d093be7 |
| artifacts/decisions/DEC-008.md | 026bb837880de8af160ede4e61cd50d15d5de8a71962e0e149500331257fd3df |
| artifacts/decisions/DEC-009.md | bff0d17b15e898814cdd8a85a989d9196f9bf50d71df36304970f6bd1134c69b |
| artifacts/evidence/SRC-003.md | a966c8146324b70448e525f9a700fcf3de571e91fa01f411068c9c44a8127a11 |
| artifacts/evidence/SRC-004.md | 822eced1ae1f279c2ac36590bbff2ae8c4b025ceef107ac75ffc380d3fc4832a |
| artifacts/evidence/SRC-007.md | a86a6024ab57fa2a7408a25e88d8c2103db4f545267592236ee03e114234740d |
| artifacts/evidence/SRC-008.md | dd39cfe49de976a7e34a64db32565a54ce227df6c4e1ec2d566245c06788f28d |
| artifacts/evidence/SRC-025.md | f008449fa7a6f555114c35a6b9bfe856b79d19ee3aace3c67cf854d94173704c |
| artifacts/evidence/SRC-026.md | e4079ef146c3fab7e52b9302849e20b5627ffff2ca404f036670bed11f97ad96 |
| artifacts/evidence/SRC-027.md | 7ce1b4df62459d51a909204190b25950b3bef244d41ea8fa07a84cafe17ec2b2 |
| artifacts/evidence/SRC-028.md | b11c560d008a742cc0a5f8c10f57826e17f4032a453cbb640e0ca968e82f4e3f |
| artifacts/evidence/SRC-029.md | e83d490c19a38e987d65afb8c76c0f0bd2ca4cd37430ad579dcc890bc1de5799 |
| artifacts/evidence/SRC-030.md | 4405308a9a2385650edbbfa808339e48d55dde29f95f791bdea7dede2566633a |
| artifacts/evidence/SRC-031.md | 6fa581e746ec0abe7432169da5d905eb96b87d2a27525f0f37556597f88a2860 |
| artifacts/evidence/SRC-032.md | 04ea23b40f673f71b77d04373582f532e3c8c2a5905674d671be3bde8a84d455 |
| artifacts/evidence/SRC-034.md | 35a158e8b9d449fef694920205aa1fd408fba899f84e01347aeda5e8408251be |
| artifacts/evidence/SRC-036.md | c2442ef4aec7548d4389e1387520b9e7b3e3d886e22642e82c2a1b8e8d2539ca |
| artifacts/evidence/SRC-037.md | 593f062bdecc857e4a6d794a39a945a64a3bd8a555db8a37a31c37c090e00c0e |
