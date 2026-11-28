# Changelog

## [1.6.0]

### Features

- add write confirmation setting (205ba0c5)
- add configurable write confirmation override (db2a7c42)

### Fixes

- report config-based authorization (de595de8)
- remove duplicate authorization block (20489a21)
- report effective write authorization (235357b0)
- validate authorization setting (32f8084c)
- use direct user edits as authorization (85b20f46)
- prevent bytecode cache in vendor directory (0391bfd0)

### Documentation

- clarify config authorization semantics (94716e65)
- expose authorization configuration (8f2f098d)
- document configurable write confirmation (4baf30d8)
- document configurable write confirmation (63cb22f5)
- document configurable confirmation override (5354ceaf)
- document configurable confirmation override (a172df14)
- document configurable confirmation override (4e2214f2)
- clarify direct config authorization (b739046e)
- clarify direct config authorization (801d5814)
- document current svf command behavior (4acad099)
- document configuration discovery features (b0869bf3)

### Maintenance

- bumped (5f156629)
- cover configurable write confirmation (a2d60f27)


All notable changes to SemVer Forge are documented here.

This project follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

<<<<<<< Updated upstream
### Added
- Added explicit `text-pattern` synchronization targets for embedded project-version references in arbitrary text files.
- Added validation and documentation for literal `{version}` patterns, including multiple references in one file and mixed-version rejection.
||||||| Stash base
=======
### Features

- add write authorization flag (2b34f97e)
- replace dry-run with write authorization (d3fc5977)
- update changelog with version bump (d402f987)
- accept custom discovery keys (8c3c6ff1)
- scan text files for configured version keys (eb69cc17)
- validate custom discovery key configuration (cc4883be)
- add configurable custom discovery keys (5ab0be58)
- add changelog reconciliation and intelligent commits (9d0dc660)
- display version source as nested TOML table data (3121061c)
- install svf and configuration manual with legacy alias (87f6a09e)
- install svf commands and both manual sections (c7221392)
- add svf Termux launcher (4ea4bbfa)
- add svf source-tree launcher (b32f2d0b)
- expose svf executable with compatibility alias (e69e5141)
- add svf command and readable config listing (7ef53482)
- keep normal command output concise (e23fc735)
- add verbose and debug output modes (7d21b38e)
- add scoped config management and read-only checks (af6ac0e5)
- recognize Debian control version fields (6ecb65a1)
- add recursive metadata discovery flag (b7d03d9c)
- add round-trip YAML version adapter (c290e7f2)
- add recursive metadata discovery (acc30761)
- reduce public commands to init next and sync (1032c2f4)
- derive recognized test and build commands from CI (0d4ec0a5)
- discover Node and Rust test and build workflows (8e7faa11)
- safely synchronize TOML version fields (f3c4b879)
- make init discover project configuration before writing (05c7deb0)
- implement project metadata and build discovery (94b7f2b2)
- route release planning through backend interface (b611fdd3)
- add operation logging and VCS architecture tests (2c3c2efa)
- add operation logging and VCS architecture tests (220d98b0)
- expose Git backend capability detection (814aa456)
- add local operation logging and VCS backend boundary (af781026)
- add local operation logging and VCS backend boundary (3a1ccf6e)
- add local operation logging and VCS backend boundary (105f3b90)

### Fixes

- fixed packaged outpy behaviour (f6c11568)
- recursively package semver_forge source (e97fb6bf)
- include commit module in package payload (4896c4d6)
- repair authorization test syntax (33ebe060)
- remove shadowed changelog resolver import (5e9e5d45)
- resolve CI lint and changelog path errors (02c2cb47)
- restore commit type constants import (6da9cd68)
- remove duplicate authorization flag (c6979454)
- authorize history-boundary writes (62c99139)
- authorize after generated files are known (18c8c8f4)
- require authorization for all writes (c09d10ce)
- require authorization for write operations (5936b919)
- remove unused changelog result (160d314c)
- report changelog preview correctly (d7058ea1)
- correct custom key regex (c3da210d)
- correct custom key regex (ec2d6a02)
- correct custom key text matching (78be1b26)
- format configuration listing metadata (2291a7af)
- mark svf source launcher executable (9cf6be3a)
- synchronize runtime version to 1.3.0 (a85ca855)
- preserve verbatim config output (a1970df3)
- restore original command output behavior (64c4a195)
- restore original command output behavior (1c9d265a)
- restore original command output behavior (8fa1267b)
- restore original command output behavior (675c7f83)
- restore original command output behavior (7c5ec82a)
- restore original command output behavior (3b9a162d)
- restore init next and sync output (f11cb187)
- preserve exact config text and satisfy lint (73338a8c)
- correct newline escapes in summaries (48612e20)
- correct canonical VERSION file contents (4119c227)
- render concise output with real line breaks (9ccf9a04)
- correct output formatting and imports (2b0acad5)
- allow verbosity flags with config operations (f395ce4e)
- include new CLI modules in package (94d7d024)
- synced build files (de90f5a1)
- Merge pull request #6 from GR00T-User-706/fix/termux-runtime-dependencies (7ceaefc8)
- align project configuration with 1.0.0 and disabled releases (18513442)
- preserve merge-base history boundary for clean PR merge (4119db74)
- align project config with 1.0.0 and disabled release policy (31a5307a)
- accept YAML canonical version sources (0d4364b2)
- report only discovered initialization fields (e91bd8f5)
- correct generated config source syntax (5a453dd1)
- stop generating obsolete release policy (5bbc00e8)
- restore CLI formatting and legacy config reuse (a64fd99e)
- restore readable CLI result formatting (a38a5821)
- propagate unreadable YAML metadata errors (a300b166)
- align project tracking baseline with 1.0.0 (1f360285)
- align Termux manifest version with 1.0.0 (89a7bb9a)
- align package version with 1.0.0 (68f3d2bf)
- align package metadata with version 1.0.0 (1f30b254)
- synchronize VERSION to 1.0.0 (2a2caba8)
- retain changelog path confinement while releases are disabled (6e0064df)
- report traversal and missing YAML dependency errors (1e2cb12c)
- reject non-mapping YAML version paths (54c7e39a)
- distinguish missing YAML keys from scalar parents (df579a67)
- deduplicate targets by resolved file path (4488bd40)
- validate YAML dotted paths before updating (64d2a9d4)
- reject conflicting duplicate target definitions (9b0d02c3)
- account for unchanged canonical version source (9bed5b4c)
- correct Debian version field matcher (a4df52c2)
- recognize Debian control version fields (8cf22a4e)
- correct newline fixtures in sync CLI test (a01ce3b6)
- include Debian control metadata safely (d0a455a7)
- correct YAML adapter parsing and serialization (0b6bc931)
- correct next result output syntax (4486fab9)
- safely insert missing history boundary (7ef92603)
- correct baseline insertion escaping (5a2bd0e7)
- establish initial Git history boundary (810ee049)
- preview configured file updates (45c4b1df)
- correct baseline regex escaping (606b9ccf)
- correct config boundary update matching (f484a443)
- expose semver-forge CLI entry point (716c1cbe)
- honor persisted history boundary (efbb1fc5)
- persist processed Git boundary (13ba0b6e)
- validate changelog destination before release writes (8fd04108)
- validate changelog destination before release writes (6da12a0b)
- tighten changelog release safeguards (cc687c65)
- tighten changelog release safeguards (22c3991a)
- tighten changelog release safeguards (9cae2734)
- tighten changelog release safeguards (cd56081b)
- address release workflow review findings (4c30643c)
- address release workflow review findings (a71713e6)
- address release workflow review findings (b49c9771)
- address release workflow review findings (afd6e384)
- address release workflow review findings (ed1f644f)
- address release workflow review findings (6ae1db23)
- address release workflow review findings (93878c2d)
- address release workflow review findings (04503926)
- address release workflow review findings (ed3def68)
- format list and nested command results (2a051da0)
- preserve changelog entries prepared before release (568d2122)
- make changelog command update configured changelog (b29a4359)
- reject unsupported YAML version source declarations (dcd412d8)
- accept Debian changelog as a discovered version source (72802fb7)
- reuse existing SemVer Forge config during init (66fd5182)
- reject duplicate SemVer Forge TOML configurations (6fd8badb)
- remove package build option from release command (bd730d8a)
- retain versioned Debian package filename (8cf372e5)
- synchronize canonical VERSION with project metadata (f44c2b54)
- validate discovery before overwrite prompt (f6b47873)
- allow Cargo metadata fallback when fields are absent (3aa3455b)
- report no generated paths staged after successful commit (9456f30e)
- ignore empty metadata values across manifests (aaae605d)
- separate staging errors and unify retry push handling (afa253ef)
- support commented TOML headers and Debian changelog sources (f987c89d)
- parse Debian changelog and fill metadata fallbacks (b83757ab)
- compare generated VERSION with newline-terminated value (b46be5a6)
- correct workflow discovery evidence syntax (353264b4)
- correct newline assertion in init test (9524ee77)
- normalize discovered workflow text (c6c19e9c)
- use supported diagnostic event interface (1f4a3e93)
- correct generated newline handling (74c102a7)
- correct generated newline handling (59579d10)
- simplify safe version source discovery (63b047d6)
- validate generated TOML on Python 3.10 (a4944aaf)
- correct version discovery patterns (c1bd0414)
- implement structure-preserving TOML version updates (4e6ad8d1)
- support Python 3.10 and expose discovery entry point (0531eb4c)
- declare Python 3.10 TOML compatibility dependency (8b5a724e)
- support TOML loading on Python 3.10 (677997b8)
- correct adjacent version precedence test (dcd8693f)
- resolve remaining Ruff correctness diagnostics (73882a0a)
- resolve remaining Ruff correctness diagnostics (677fdbd3)
- resolve remaining Ruff correctness diagnostics (8a0f3605)
- resolve remaining Ruff correctness diagnostics (26fdc872)
- correct retry branch formatting (e279650b)
- attempt remote push after successful commit retry (e3cfa098)
- ask before retrying a failed initialization commit (e9dcd346)
- apply process lock and credential redaction (a390edd8)
- serialize concurrent writers and redact credential-like values (c3fc37f8)
- commit generated paths without disturbing staged work (60b4c7d2)
- write VERSION with a real newline (a0f700d6)
- correct Git backend declaration (0caba02f)
- correct Git backend module declaration (44a1c7af)
- keep internal diagnostics outside project directories (2699fc00)
- safely commit only generated project files (328a142e)

### Documentation

- updsted config (bd3286b9)
- require interactive authorization for writes (2f8b3981)
- document write authorization (296b99af)
- document write authorization (eb388d1b)
- document changelog updates (22d65551)
- clarify svf version ownership (293fbc78)
- list custom discovery configuration (282cca2f)
- document custom discovery keys (dafa8a9d)
- explain custom discovery keys (372df98b)
- document custom discovery keys (14cb33c8)
- fix CLI command list formatting (3100aa7c)
- make svf the sole command (713399c5)
- clarify TOML inline table line rules (dea49d2a)
- clarify TOML inline table line rules (a0a3ce61)
- keep TOML inline tables on one line (69ed38fb)
- correct inline table examples for TOML 1.0 (db879525)
- correct inline table examples for TOML 1.0 (1efeeebe)
- clarify validation and path boundaries (a39bae1c)
- clarify read-only configuration validation (162fb1c1)
- identify TOML specification version (8b7e5ee4)
- repair command reference table formatting (97a5cddf)
- identify the TOML v1.0.0 specification (7874c833)
- correct svf diagnostics command examples (b9410b81)
- use svf in troubleshooting guidance (583351b4)
- finish svf help examples (188f07cd)
- correct svf diagnostics examples (5907aeac)
- clarify shell source key default (09cdf2ca)
- specify shell source default key (2882a542)
- correct diagnostics command examples (72cc5c72)
- use svf in command examples (821464b3)
- record svf CLI and configuration documentation (09e51454)
- use svf in configuration error guidance (be96e56c)
- use svf command in README (12445971)
- document svf command and configuration manual (932115df)
- document TOML syntax and full schema (1863b03c)
- use svf in installation instructions (94eef1bd)
- document svf command and man pages (9f225070)
- retain legacy semver-forge manual alias (e908573f)
- add TOML configuration manual (cf5aee43)
- add svf CLI manual (a4ea5054)
- updsted ignore list (f580a27d)
- expose output flags in command help (d574450b)
- record CLI output and help improvements (b20ea943)
- expand command help descriptions (6cf21bad)
- expand command and configuration manual (ff0d2060)
- explain concise output and diagnostic flags (8f8a981f)
- document concise check output (39d4b932)
- document config output and verbosity modes (52cb5779)
- reference project-specific standards for contributors (fd5b7734)
- reference project-specific standards in agent rules (232a2d05)
- record Termux packaging fix (427cd738)
- link project standards from README (a23c2110)
- record project standards documentation (733baed1)
- add project-specific documentation standards (3bb12684)
- add packaging parity contribution requirements (d35b08a4)
- add cross-platform packaging and user documentation rules (e1e4975e)
- format legacy release note (0f449a2c)
- record recursive metadata support in 1.0.0 (b10b1ca4)
- update installed manual version to 1.0.0 (74186214)
- remove inactive release policy from config reference (3f3d3503)
- clarify generated configuration and disabled release settings (5e2b2697)
- record initialization and config fixes (747495cc)
- clarify disabled release configuration (77c494fd)
- remove obsolete release settings from config template (104d0f05)
- restore 1.0.0 changelog history (b98dba35)
- correct project-specific versioning policy (b6ebd999)
- preserve single project config guidance (486cf50f)
- remove disabled release claims from package description (dbc90c64)
- align package description with disabled releases (6c88f8e5)
- document recursive sync discovery (d977ff42)
- document YAML runtime dependency (0e1d738e)
- document YAML support and disabled release workflow (b566c2bf)
- document recursive discovery option (33c9aca5)
- document recursive metadata discovery (f98d97b2)
- replace obsolete command reference (1fd02c77)
- document the three-command interface (659e23e2)
- finalize 0.3.0 entry (965419e1)
- record simplified three-command interface (317067cb)
- document the three-command workflow (a98f540d)
- record 1.0.0 breaking release changes (87bb43a3)
- explain standalone changelog preparation workflow (8e779bd3)
- clarify changelog command writes configured file (70ff7918)
- explain changelog command writes and dry-run behavior (a1d0ecc4)
- document changelog file update behavior (8a147ace)
- add current release examples to man page (e35cca0a)
- correct TOML synchronization description (8fb20e57)
- remove build hooks from example configuration (a27c9ec2)
- separate package build process from SemVer Forge release (84d6edf8)
- remove stale build options from CLI reference (faba7c93)
- correct README release and configuration behavior (a34278ff)
- correct release and synchronization guidance (49fa9073)
- correct release and synchronization guidance (e8de79ea)
- correct release and synchronization guidance (c74c2622)
- correct release and synchronization guidance (4a99e38f)
- correct release and synchronization guidance (8d83a6d5)
- moved old install and uninstall scriots to archive/scripts and made the new install and unistall scripts for the new termux/deb package (149520be)
- invoke build helper through bash (185b74f5)
- document package build and upgrade workflow (2ee5b111)
- document 0.2.0 implementation history (17b2ca93)
- document Debian changelog version adapter (1f3706d4)
- record review-driven correctness fixes (125c0612)
- document init commit and push side effects (d469fc2d)
- clarify path-limited commits and staging failures (f434e1df)
- record discovery-first init changes in changelog (4db4404e)
- update init command reference (42422ca4)
- describe discovery-driven initialization and TOML sync (34247136)
- clarify path-limited initialization commits (18543057)
- clarify path-limited initialization commits (4b7f2a08)
- clarify path-limited initialization commits (ab9ae30f)
- clarify path-limited initialization commits (b3b82e39)
- format release entry correctly (d4990094)
- document logging, initialization, and VCS boundaries (ab259633)
- document logging, initialization, and VCS boundaries (818cb18c)
- document logging, initialization, and VCS boundaries (9a270801)
- document logging, initialization, and VCS boundaries (d55614c6)
- document logging, initialization, and VCS boundaries (09986eac)
- document logging, initialization, and VCS boundaries (bac9b1d2)
- document logging, initialization, and VCS boundaries (edccd57a)

### Maintenance

- updated version, now being tracked by semverforge (1c98a9a1)
- version bump (7e7b0449)
- match Ruff quote formatting (5a9140c9)
- remove excess blank line (d0af234a)
- match Ruff string formatting (434952f6)
- align fixture formatting (d045e251)
- restore top-level spacing (68a71e59)
- restore top-level spacing (41b10027)
- match Ruff formatting (b5d4167d)
- match Ruff formatting (43beceec)
- match Ruff formatting (34215dcf)
- match Ruff formatting (570c4d30)
- match Ruff formatting (e84ace43)
- authorize configured custom key sync (70434ecd)
- authorize remaining mutating cases (86a8073c)
- update remaining help expectation (9f3b6b2f)
- wrap long test lines (cf6aec24)
- wrap long test fixtures (e46a18be)
- replace removed sync dry-run coverage (22ed87e1)
- authorize mutating initialization cases (1f1f6052)
- authorize mutating output mode checks (5b475234)
- update help command coverage (792d8ec5)
- satisfy current Ruff line limits (fc5fadd8)
- satisfy current Ruff checks (e995934c)
- authorize changelog update test (7b80e076)
- authorize mutating discovery tests (d393655a)
- verify changelog update (24c74966)
- cover custom discovery key option (08671a28)
- cover configurable custom version keys (d04513eb)
- remove temporary stale branch cleanup workflow (6762e86d)
- add temporary stale branch cleanup workflow (cb294df8)
- remove temporary merge reconciliation workflow (7cea204e)
- enable temporary merge workflow for PR reconciliation (3f13877f)
- enable temporary merge workflow for PR reconciliation (bc2867f0)
- trigger temporary merge reconciliation (526f76df)
- add temporary merge reconciliation workflow (28c0392a)
- add temporary merge reconciliation workflow (f51b815a)
- install only svf executable (7aa77b55)
- make svf the sole executable (167df231)
- assert nested source settings are displayed hierarchically (a24f4ad9)
- add module-level spacing (0302ed84)
- add module-level spacing (c7bbb23d)
- match formatter output (977fc412)
- match formatter output (9734031c)
- wrap configuration listing descriptions (d2c62a4e)
- validate svf help and manual pages (1b8df778)
- verify grouped configuration listing and preserve sync output (7fe72f47)
- cover svf command and configuration manpage (a04d6647)
- include manual pages in source distributions (018d84b7)
- add blank test file (36ced845)
- version bump (4cffee1c)
- cover stable next and sync output (334913c0)
- apply required formatting (eb25fd91)
- apply required formatting (bc3f4a72)
- bump project version to 1.2.0 (279f8351)
- align Termux manifest version (d644b999)
- align package version (6a25e95d)
- bump canonical version to 1.2.0 (dedaa7e9)
- bump project version to 1.2.0 (c4c9745c)
- document CLI output improvements (d5b8b1a6)
- cover concise and diagnostic output modes (0115cb1d)
- addressed a merge conflict (8cec1f77)
- bump version to 1.0.1 (e94bf973)
- bump version to 1.0.1 (811f96c2)
- bump version to 1.0.1 (c0dcf958)
- set SemVer Forge history baseline after 1.0.0 integration (764d01c4)
- cover YAML canonical version source config (2b9bcc42)
- assert initialization omits release policy (ecd8e4d7)
- initialize SemVer Forge project configuration (fba98794)
- initialize SemVer Forge project configuration (d19816b4)
- fix metadata test formatting (9c73ddc8)
- correct discovery test spacing (34d41018)
- align discovery expectations with documented inference (c48dd3af)
- correct YAML fixture newline (e2656d9e)
- correct YAML discovery fixture (9f958a8d)
- cover unreadable YAML metadata (ac57be19)
- fix release version fixture newline (febaeeed)
- preserve changelog path safety coverage (ffd855f0)
- fail on unreadable directory traversal (96f3b681)
- match Ruff formatter output (3958390e)
- assert current help and version behavior (1f31fd14)
- align help coverage with supported commands (3e76d37a)
- wrap configured sync target fixture (f10177c9)
- wrap baseline formatter expression (eb133dfb)
- restore TOML fixture string formatting (2090eb48)
- apply Ruff formatting to metadata discovery tests (e7f6072a)
- apply Ruff formatting to metadata discovery (1fe8c637)
- apply Ruff formatting (ab71e421)
- simplify discovered target assertion (9f649881)
- wrap recursive sync target expectation (5b885c96)
- cover invalid YAML dotted path parents (e709b718)
- cover duplicate and conflicting targets (e03b6482)
- verify discovery merges with configured targets (d71aecfe)
- cover nested Debian control metadata (7c0f33c8)
- align manifest fallback with 0.3.0 (c3bac97c)
- align canonical version with 0.3.0 release (444913a5)
- cover YAML validation and idempotence (b5c4169e)
- package recursive metadata discovery module (e03fc15a)
- sort metadata discovery imports (706555a2)
- cover recursive sync dry-run CLI (4f6f28ba)
- assert release execution remains disabled (4089fab7)
- cover recursive metadata and YAML synchronization (60501d27)
- disable release execution pending activation (c340afe6)
- add round-trip YAML parser (32f2871d)
- merge main into release build config discovery (25ed7fce)
- initialize SemVer Forge project configuration (f5997834)
- initialize SemVer Forge project configuration (c9ae2c93)
- make baseline updates explicit and safe (3e1b1cff)
- format simplified command parser (e4adfa1e)
- bump SemVer Forge to 0.3.0 (a6cc8218)
- format changelog tests (3668ad75)
- apply Ruff formatting (de4a81d7)
- apply Ruff formatting (096d7e12)
- synchronize major version metadata (e3d1603d)
- cover nested and list output formatting (bcf916e7)
- cover changelog writes dry runs and duplicate versions (1db2477d)
- wrap version source validation message (abd875ac)
- wrap release command description (3f14028a)
- correct legacy TOML fixture newlines (90cdb385)
- ensure init reuses legacy config filename (b20d2b05)
- ensure release CLI excludes package build option (45ee6727)
- assert discovery excludes build orchestration (972bfe1f)
- reject duplicate SemVer Forge config files (a25194b7)
- prepare config discovery coverage (0afa070c)
- align discovery tests with release and build separation (ef008b68)
- stop inferring build commands in version discovery (5f9a0268)
- keep package builds outside release orchestration (6facac64)
- add version-aware deb build helper (636b7221)
- add Termux CLI launcher (0f503072)
- add termux-create-package manifest (eaef9cee)
- use real newlines in version conflict fixture (6597e3b5)
- initialize SemVer Forge project configuration (666e570a)
- validate conflicts before overwrite confirmation (b89914a8)
- resolve final lint and formatting conflict (70964426)
- wrap final long status message (44ff27ef)
- resolve final Ruff line-length finding (ccaea237)
- apply Ruff formatting (d9e3216f)
- apply Ruff formatting (5bdd17e4)
- apply Ruff formatting (376e9d82)
- wrap final Ruff line-length violation (e91211d8)
- resolve remaining Ruff findings (2499cd57)
- resolve remaining Ruff findings (08726d50)
- resolve remaining Ruff findings (b10c644d)
- use capture_output for subprocess results (86b813fe)
- use capture_output for subprocess results (f8ba927c)
- use capture_output for subprocess results (569155b1)
- use capture_output for subprocess results (64535fd3)
- use capture_output for subprocess results (a1c9a101)
- wrap remaining long lines for Ruff (c9bb0fb5)
- wrap remaining long lines for Ruff (217a88d4)
- wrap remaining long lines for Ruff (6bc2411e)
- apply Ruff formatting and safe fixes (8b4813f1)
- preserve Ruff autofixes when lint findings remain (151893bb)
- run Ruff autofix workflow on its branch setup (28f7bd43)
- verify Debian changelog reads after synchronization (e8141905)
- correct newline fixtures in regression coverage (c71043ea)
- correct newline fixtures in regression coverage (6ae57611)
- cover staged work and ignored generated files (c49ccf26)
- cover TOML table headers with comments (bfb8efb6)
- cover Debian versions and metadata fallback (03fb957e)
- format initializer tests (d41eba22)
- wrap discovery test fixture strings (f496ad54)
- wrap README discovery expression (2c2ebd70)
- format project discovery imports and exceptions (c7e005b8)
- assert discovered initializer output instead of static template (a28400dd)
- remove obsolete initializer imports (e999c290)
- verify discovery-driven initialization behavior (291d532f)
- cover project discovery and TOML version synchronization (a0a3eee4)
- remove unused synchronization import (33d784a3)
- add manual Ruff formatting and safe autofix workflow (9d19cf49)
- run lint once outside Python test matrix (c2925da7)
- normalize imports in new modules and tests (b2edebeb)
- normalize imports in new modules and tests (334accad)
- normalize imports in new modules and tests (46f3539f)
- verify credential redaction (2e61c034)
- cover standalone and safe Git initialization (34664f93)
- prepare 0.2.0 (74e87401)
- prepare 0.2.0 (1b70f294)
- prepare 0.2.0 (8d97185b)

### Other Changes

- Merge branch 'main' of github.com:GR00T-User-706/semver-forge (6837d475)
- Merge branch 'main' of github.com:GR00T-User-706/semver-forge (4f8a6a51)
- Merge branch 'main' of github.com:GR00T-User-706/semver-forge (304975aa)
- house keeping (cd12481b)
- chore:house keeping (6a228241)
- Merge pull request #8 from GR00T-User-706/feat/custom-discovery-key (39bd1406)
- Merge pull request #7 from GR00T-User-706/feat/config-scopes-check-discovery (b9125b6f)
- reconcile actual main into working branch (b9d58f85)
- Mass repo commit for all local repos (11467527)
- Mass repo commit for all local repos (7bf4ab49)
- Format restored discovery module (ef5eb038)
- Restore project discovery implementation without inactive release policy (46c34b12)
- Restore project discovery implementation without inactive release policy (15e5c51a)
- Preserve existing changelog entries and record CI syntax fix (f4ec68d0)
- Fix malformed discovery module docstring (1a340985)
- Correct temporary builder compatibility patch (cbf0fe98)
- Correct temporary builder compatibility patch (1b5ee3cd)
- Correct temporary builder compatibility patch (f281eb36)
- Patch Termux builder safely for Python 3.14 (8f24a148)
- Record Termux package dependency fix (76a38f22)
- Document package-owned Termux runtime dependency (19d8670f)
- Stage Termux runtime dependencies in package build (07432488)
- Load package-owned YAML runtime dependency (3f1e2eba)
- Bundle Termux runtime YAML dependency (86320565)
- Merge pull request #5 from GR00T-User-706/feat/recursive-metadata-sync (495fc2c5)
- Merge main into recursive metadata sync (3587fd01)
- Merge pull request #4 from GR00T-User-706/fix/release-build-config-discovery (0dfe4c5e)
- Merge pull request #3 from GR00T-User-706/feat/termux-deb-package (9dc97d17)
- Merge pull request #2 from GR00T-User-706/fix/release-history-version-init (ba40ade8)
- Merge pull request #1 from GR00T-User-706/feature/logging-init-vcs-boundary (7afafb4b)
- added the correct README.md (c3e33c18)
- initial commit creating the project and all included files (f215d5b7)
- Initial commit (4a7edbaa)
>>>>>>> Stashed changes

### Features

- validate embedded text version targets (3e1c2954)
- validate embedded text version targets (cc3204bd)
- support embedded text version targets (04a5bab5)

### Fixes

- accumulate multiple text patterns per file (18029faa)
- format text-pattern validation (1e69d271)
- wrap semantic version regex (5b7a0784)
- use real newlines in pattern cases (d4973268)
- satisfy lint for embedded version targets (073ac9c1)
- satisfy lint for embedded version targets (1685c3aa)
- satisfy lint for embedded version targets (4d8bb7ae)
- satisfy lint for embedded version targets (fc13c91d)
- satisfy lint for embedded version targets (12b1fd8a)
- allow multiple embedded patterns per file (75d01782)
- correct semantic version pattern regex (9dadc4c2)
- match complete semantic versions in text patterns (b1a14fb7)
- distinguish embedded text patterns (f288ee1f)
- validate embedded source patterns (ce649c4a)
- correct embedded pattern matcher (eb25ae30)
- wire embedded text pattern adapter (736069aa)

### Documentation

- Update README with installation details and remove workflow note (fa0c4c6f)
- document embedded version targets (f11f0d73)
- record embedded version synchronization feature (ce0a2d5e)
- expose embedded text target behavior in help (311d69e7)
- show embedded text target syntax (49e73c45)
- document embedded text synchronization (e844261c)
- document embedded text synchronization (8e6d4867)
- document embedded text version targets (e002c749)
- include text-pattern source type (2711279b)

### Maintenance

- cover embedded text version targets (2fa2e189)


## [1.2.1] - 2026-11-04

### Fixed
- Restored the original structured output for `init`, `next`, and `sync`; `--verbose` and `--debug` no longer alter successful output for those commands.
- Added regression coverage ensuring `next` and `sync` output is identical with and without verbosity flags.

## [1.2.0] - 2026-11-04

### Added
- Added global `--verbose` and `--debug` output modes, concise default check output, direct TOML display for `config`, and recognized-key listing with `config --list`.
- Expanded command help and the manpage with command behavior, configuration key meanings, valid values, syntax, and examples.

### Changed
- Separated normal CLI output from expanded operational and diagnostic reports.

## [1.2.0] - 2026-11-04

### Added
- Added layered system, user, and project configuration management with get/set/unset/edit operations.
- Added read-only project diagnostics for version synchronization and configuration scopes.
- Persist discovered synchronization targets before sync, with deduplicated merging and dry-run previews.
- Vendor the pure-Python `ruamel.yaml` runtime dependency in Termux packages so YAML metadata support is available without a separate pip install.

### Fixed
- Added the `check.py` and `config_scopes.py` modules to the Termux package payload so the installed CLI includes its newly introduced imports.
- Corrected initialization reporting so it only reads fields actually returned by project discovery.
- Made generated configurations omit inactive release, test-command, build-command, and artifact policy.
- Kept CLI result formatting compatible with nested dictionaries and lists.
- Load the Termux package-owned vendor directory before the application modules.
- Verify build prerequisites and the generated `.deb` artifact in the Termux build script.
- Fixed the malformed closing docstring in `discovery.py` that prevented linting and test collection.

### Changed
- Document the distinction between build-time manifest-parser requirements and package-owned runtime dependencies.

## [1.0.0] - 2026-10-26

### Added
- Added recursive discovery and synchronization of supported version metadata, including unambiguous YAML version fields.
- Added YAML canonical version-source support with round-trip updates that preserve comments and unrelated fields.

### Removed
- Removed the incompatible release --build option and release-time test/build/artifact configuration. Package builds and tests remain the responsibility of CI and the project's packaging workflow.

### Fixed
- Confined changelog writes to paths inside the project root, including symlink resolution.
- Refresh existing proposed-version changelog sections and reject changelog generation when no release is permitted.
- Corrected CLI formatting for nested and list command output.

## [0.3.0] - 2026-10-28

### Changed
- Reduced the public CLI to init, next, and sync.
- Made next apply the inferred version change and persist its processed Git history boundary.
- Added the installed semver-forge console entry point.
- Removed release, verification, comparison, history, diagnostics, and other redundant commands from the public interface.

## [0.2.0] - 2026-10-24

### Added
- Project initialization and discovery across Python, Node.js, Rust, and generic repositories.
- Detection of project identity, existing version sources, synchronization targets, test/build commands, artifact paths, and changelog conventions.
- Semantic release planning from Git history, including Conventional Commit impact rules and breaking-change handling.
- Version synchronization for supported project metadata, including TOML manifests and Debian changelogs.
- Local release workflow with generated release notes, configured checks, version synchronization, and annotated Git tags.
- A version-control boundary with Git as the initial backend.
- Bounded user-local operation diagnostics.
- CLI commands for initialization, diagnostics, current version, status, history, validation, comparison, bumping, synchronization, changelog generation, release verification, installation, and removal.

### Changed
- Initialization now discovers project metadata before generating configuration and can operate outside a Git repository.
- Initialization stages and commits only files it generated, preserving unrelated staged changes.
- Existing VERSION values are preserved during discovery; conflicting recognized version sources are reported instead of silently choosing one.
- Configuration generation derives project-specific values rather than relying on a generic project template.
- Version synchronization validates targets before writing and preserves unrelated TOML structure and comments.
- Release operations require explicit authorization for writes and do not push releases to a remote.

### Fixed
- Initialization supports Python 3.10 through the tomli fallback when the standard-library TOML parser is unavailable.
- Discovery falls back when individual manifests lack usable project metadata.
- TOML table headers with trailing comments are handled during synchronization.
- Debian changelog version headers are recognized for supported SemVer-compatible versions.
- Initialization reports staging and commit failures separately and preserves local commits when a configured remote push fails.
- CLI output and documentation were brought into line with the implemented command behavior.
- Ruff lint and formatting findings were resolved without disabling lint rules.

## [0.1.0] - 2026-10-23

### Added
- Initial SemVer Forge project scaffold.
- Python package layout, build metadata, test configuration, documentation, and GitHub Actions workflows.

---

The 0.2.0 notes consolidate the implementation history into user-facing changes.
Individual formatting, lint-only, and intermediate development commits are intentionally
grouped under the feature or fix they contributed to rather than listed as separate release
entries.
