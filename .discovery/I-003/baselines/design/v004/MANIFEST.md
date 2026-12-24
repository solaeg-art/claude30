# Bundle design v004

Initiative: I-003
Type: design
Version: v004
Frozen: 2026-12-24T18:54:51Z
Parent-requirements: v015 sha256:e72e646e204bcc05a6f2181d30dfdcdb6b88a89d340563cdab1b42ab8d937535
Previous: v003 sha256:8bad6b0d5a5a042fbaf4d9a5788fca41e53fe7a1438a37d88f6ad879bc9ffab5

| Path | SHA-256 |
| --- | --- |
| artifacts/03-options.md | e8f20b87c01b5f05038b218ddbf63698d2fb4696fc1373b1b9183e09cacda291 |
| artifacts/04-system-design.md | a3d1c4efc67aa72c00393b799c0668203976ec07568276e496767107e6ce887c |
| artifacts/05-data-and-risk.md | dad04193467610a0e7565d03036bd34f5666a5735263aa323548976bc8b2be63 |
| artifacts/adr/ADR-001.md | b4eb75b7d75677b9aaae450586301e263ccd19a1b8fddba419d2a86d5db9eb8b |
| artifacts/adr/ADR-002.md | 2ff4cb20c55c624056af94db8e9bb5f130e0d94e5a2020c59b402b6a40b066c5 |
| artifacts/adr/ADR-003.md | 60582ce152461aa7ba46273ef32e035e7b8433c4ed2a8e01efcfa259779e069e |
| artifacts/adr/ADR-004.md | aaf91102e3e32937fa46e5885dc31b5adc8098a75b59057621605243b465f0ab |
| artifacts/adr/ADR-005.md | 22dac27848420aaf96c5acc3c194c2eb82864d2675136c4933e292834056b12d |
| artifacts/adr/ADR-006.md | 15a038f76b4c8ed10323d8bd8c9e66f34d1637e6c0823eeb1f13dcf54c01450f |
| artifacts/adr/ADR-007.md | e84e7c8571d9f21280a31bc5f811cc1345c7ab056e81af531d98be22cdbbe3f1 |
| artifacts/adr/ADR-008.md | 2f179a817242194adc982af585d590b2b140172e0a501a0c3b55737b6ad384dc |
| artifacts/adr/ADR-009.md | 07af77150b36c3b6570400855a870326a6f561aa37d26fa0fbd247e5999186ef |
| artifacts/decisions/DEC-001.md | ff658135c4cd8a47f536b12000e43c2c42d14be1aac3976c8391068c1bf45719 |
| artifacts/decisions/DEC-002.md | 9da9eb331287fa021319c875427cb8d0c42841b6de53a296bf73be4602a4daf3 |
| artifacts/decisions/DEC-003.md | e2f208490af5bd6d0a262d6137084abf85f8b3dffeda3e33d629aca0d072da7f |
| artifacts/decisions/DEC-004.md | 2bfc5ff9df701aceb280c45f67c2c79bedd18a60a34635d3f6afd3e7ddc827a1 |
| artifacts/decisions/DEC-005.md | 86b1b355f19334d8c7b0ed49545e994a707aae0cb33b1e06e44917df5dd1163c |
| artifacts/decisions/DEC-006.md | 3c96ca51cecc23180d932f66dfb4768de57579505977437f9b58339115b46b92 |
| artifacts/decisions/DEC-007.md | 3e9cbe00213a8da0503fb4cd147f93dcf17a4a45a31cd08e07fb2a6c9d093be7 |
| artifacts/decisions/DEC-008.md | 026bb837880de8af160ede4e61cd50d15d5de8a71962e0e149500331257fd3df |
| artifacts/decisions/DEC-009.md | bff0d17b15e898814cdd8a85a989d9196f9bf50d71df36304970f6bd1134c69b |
| artifacts/decisions/DEC-010.md | 6fc13d630617b0f9b5b5ba1cca05309f5d6cbf497073d91bd1275077fbc3359c |
| artifacts/decisions/DEC-011.md | b778660adc4390b03e0fe22689dd15b149202c4301c49dd61b05f470ae4a4d6f |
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
| artifacts/evidence/SRC-038.md | 7da7d1386a3fdc1d255070ee84d652c6e45379055e54e0666e26f319130be9d0 |
| artifacts/evidence/SRC-039.md | 175583bdf779aa96898bacfb75e3b579d5be90dfa856543d28ee3e1d8ef82d48 |
| artifacts/evidence/SRC-040.md | 690ba63cd91e80d52c707e6b3d08217e1c9fdc4afb252eab537e19f6223bf55b |
