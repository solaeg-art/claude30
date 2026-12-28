# Bundle design v010

Initiative: I-003
Type: design
Version: v010
Frozen: 2026-12-28T18:16:56Z
Parent-requirements: v017 sha256:cf8935b3bf6b96300a27f0318e071dcc9250df93bef36fcac5de1ed8d30164c1
Previous: v009 sha256:e3ea99d22bc5164329a313c9fbb956f23aeba938f4d08fb6fdf5497ff80cce62

| Path | SHA-256 |
| --- | --- |
| artifacts/03-options.md | eb7a12509b5b9b61348df7b3584476f6848ab3ff7ca45eb66d0f6e8d6ecc0143 |
| artifacts/04-system-design.md | 25b337287f57a11a93965c77e32d53d5223cf6b32f20adb94156599f8efa0f79 |
| artifacts/05-data-and-risk.md | fca5dd8368818750241b5685a24c9519357c8433657e4c6c0d421c8edcef83ea |
| artifacts/adr/ADR-001.md | b4eb75b7d75677b9aaae450586301e263ccd19a1b8fddba419d2a86d5db9eb8b |
| artifacts/adr/ADR-002.md | fb24582ff1b3f79fbb94b89f88b39aedf8511a426059a2f8c79dbe96b72a94af |
| artifacts/adr/ADR-003.md | 3b55f1c2226ef1402e865f8f951ceea46b26156ef0a4fe0ea28436011bdef002 |
| artifacts/adr/ADR-004.md | 2d8b986ce3a7d528f7b11730a44da96e037e408412b9fc0ceed24542e51228b3 |
| artifacts/adr/ADR-005.md | 22dac27848420aaf96c5acc3c194c2eb82864d2675136c4933e292834056b12d |
| artifacts/adr/ADR-006.md | 6021bdda4c11ff57739f9bb569156444bb62906f31f00d5e7a270cd08623910e |
| artifacts/adr/ADR-007.md | e84e7c8571d9f21280a31bc5f811cc1345c7ab056e81af531d98be22cdbbe3f1 |
| artifacts/adr/ADR-008.md | 2f179a817242194adc982af585d590b2b140172e0a501a0c3b55737b6ad384dc |
| artifacts/adr/ADR-009.md | 07af77150b36c3b6570400855a870326a6f561aa37d26fa0fbd247e5999186ef |
| artifacts/decisions/DEC-001.md | cfaa775ffbfbc7e4e5f76c443d6f1df4a3189849531c7ed5bfcfb7632df1bc1e |
| artifacts/decisions/DEC-002.md | 9da9eb331287fa021319c875427cb8d0c42841b6de53a296bf73be4602a4daf3 |
| artifacts/decisions/DEC-003.md | e2f208490af5bd6d0a262d6137084abf85f8b3dffeda3e33d629aca0d072da7f |
| artifacts/decisions/DEC-004.md | 2bfc5ff9df701aceb280c45f67c2c79bedd18a60a34635d3f6afd3e7ddc827a1 |
| artifacts/decisions/DEC-005.md | 86b1b355f19334d8c7b0ed49545e994a707aae0cb33b1e06e44917df5dd1163c |
| artifacts/decisions/DEC-006.md | 3c96ca51cecc23180d932f66dfb4768de57579505977437f9b58339115b46b92 |
| artifacts/decisions/DEC-007.md | 3e9cbe00213a8da0503fb4cd147f93dcf17a4a45a31cd08e07fb2a6c9d093be7 |
| artifacts/decisions/DEC-008.md | 026bb837880de8af160ede4e61cd50d15d5de8a71962e0e149500331257fd3df |
| artifacts/decisions/DEC-009.md | bff0d17b15e898814cdd8a85a989d9196f9bf50d71df36304970f6bd1134c69b |
| artifacts/decisions/DEC-010.md | c9554e786211fd1249390602d4491357ef4b352565eb6d1e7ab7977810e87a67 |
| artifacts/decisions/DEC-011.md | 490a608838728b1848f31b387459c92495667293518cb7ec7c977ec07c031580 |
| artifacts/decisions/DEC-012.md | 4409fd197e02261354f24e568c30478476fb4624943c61fa43fa4e466c1ac882 |
| artifacts/decisions/DEC-013.md | a6f19271643345d48b7636948074b566cf4d79ddc957661cd67a8d6152754727 |
| artifacts/decisions/DEC-014.md | 1c547a41486696c43111ee8d77dcabeab5adc27db391115787f450d150629a96 |
| artifacts/decisions/DEC-015.md | 6a0e23d5a611e61858bd435db125635e4e5103b0923b379319fc9ea66ca6805e |
| artifacts/decisions/DEC-016.md | 13425b90b9edf206133af2bff3abc4654404a92f4ef4f24cb57a5f4aeb611af7 |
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
| artifacts/evidence/SRC-041.md | aaca4e7757f666df505b577d5b9f2b381e65749b9146b86e85588f19ebcc2a44 |
