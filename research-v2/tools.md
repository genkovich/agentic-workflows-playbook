# Tooling facts for the coding-agent rollout handout

Fetched 2026-11-28 from primary sources (official docs sites, project READMEs / source on GitHub).

Fence labels:
- **VERBATIM** = copied from the page at the URL that follows.
- **COMPOSED** = assembled by me from documented pieces (each piece's URL is listed); the snippet as a whole does not appear on any page and has not been executed.

Raw GitHub files were fetched from `raw.githubusercontent.com`; the cited URL is the matching `github.com/.../blob/...` page.

---

## 1. git worktree

Source: https://git-scm.com/docs/git-worktree (page states "git-worktree last updated in 2.56.0", 2026-09-28).

VERBATIM synopsis (the page's `…` after `<path>` carries an invisible joiner character; otherwise identical):
```
git worktree add [-f] [--detach] [--checkout] [--lock [--reason <string>]]
		 [--orphan] [(-b | -B) <new-branch>] <path> [<commit-ish>]
git worktree list [-v | --porcelain [-z]]
git worktree lock [--reason <string>] <worktree>
git worktree move <worktree> <new-path>
git worktree prune [-n] [-v] [--expire <expire>]
git worktree remove [-f] <worktree>
git worktree repair [<path>…]
git worktree unlock <worktree>
```

VERBATIM example from the EXAMPLES section (`-b <branch> <path> <commit-ish>`):
```
$ git worktree add -b emergency-fix ../temp master
$ pushd ../temp
# ... hack hack hack ...
$ git commit -a -m 'emergency fix for boss'
$ popd
$ git worktree remove ../temp
```

Quotes (all https://git-scm.com/docs/git-worktree):

- **add**: "Create a worktree at <path> and checkout <commit-ish> into it. The new worktree is linked to the current repository, sharing everything except per-worktree files such as `HEAD`, `index`, etc."
- **add, simplest form**: "`git worktree add <path>` automatically creates a new branch whose name is the final component of <path> [...] For instance, `git worktree add ../hotfix` creates new branch `hotfix` and checks it out at path `../hotfix`. To instead work on an existing branch in a new worktree, use `git worktree add <path> <branch>`."
- **-b / -B**: "With `add`, create a new branch named <new-branch> starting at <commit-ish>, and check out <new-branch> into the new worktree. If <commit-ish> is omitted, it defaults to `HEAD`. By default, `-b` refuses to create a new branch if it already exists. `-B` overrides this safeguard, resetting <new-branch> to <commit-ish>."
- **--detach** (`-d`): "With `add`, detach `HEAD` in the new worktree." and "`git worktree add -d <path>` creates a new worktree with a detached `HEAD` at the same commit as the current branch."
- **One branch, one worktree** (under `-f, --force`): "By default, `add` refuses to create a new worktree when <commit-ish> is a branch name and is already checked out by another worktree, or if <path> is already assigned to some worktree but is missing (for instance, if <path> was deleted manually). This option overrides these safeguards."
- **list**: "List details of each worktree. The main worktree is listed first, followed by each of the linked worktrees. The output details include whether the worktree is bare, the revision currently checked out, the branch currently checked out (or "detached HEAD" if none), "locked" if the worktree is locked, "prunable" if the worktree can be pruned by the `prune` command."
- **remove**: "Remove a worktree. Only clean worktrees (no untracked files and no modification in tracked files) can be removed. Unclean worktrees or ones with submodules can be removed with `--force`. The main worktree cannot be removed."
- **prune**: "Remove worktree information in `$GIT_DIR/worktrees` for worktrees whose working trees are missing. Useful after manually removing a working tree that is no longer needed (but use "git worktree remove" next time you want to do so)."
- **lock**: "If a worktree is on a portable device or network share which is not always mounted, lock it to prevent its administrative files from being pruned automatically. This also prevents it from being moved or deleted. Optionally, specify a reason for the lock with `--reason`."
- **repair**: "Repair worktree administrative files, if possible, if they have become corrupted or outdated due to external factors. For instance, if the main worktree (or bare repository) is moved, linked worktrees will be unable to locate it. Running `repair` in the main worktree will reestablish the connection from linked worktrees back to the main worktree."
- **Shared vs per-worktree refs** (REFS): "In general, all pseudo refs are per-worktree and all refs starting with `refs/` are shared. Pseudo refs are ones like `HEAD` which are directly under `$GIT_DIR` instead of inside `$GIT_DIR/refs`. There are exceptions, however: refs inside `refs/bisect`, `refs/worktree` and `refs/rewritten` are not shared."
- **Shared config** (CONFIGURATION FILE): "By default, the repository `config` file is shared across all worktrees." Per-worktree config needs `extensions.worktreeConfig`: "the config file `.git/worktrees/<id>/config.worktree` is read after `.git/config` is."
- **Layout** (DETAILS): "Each linked worktree has a private sub-directory in the repository's `$GIT_DIR/worktrees` directory." / "Within a linked worktree, `$GIT_DIR` is set to point to this private directory [...] and `$GIT_COMMON_DIR` is set to point back to the main worktree's `$GIT_DIR`".
- **Submodules** (BUGS): "Multiple checkout in general is still experimental, and the support for submodules is incomplete. It is NOT recommended to make multiple checkouts of a superproject." Also under `move`: "the main worktree or linked worktrees containing submodules cannot be moved with this command."

Note: the page never says "object store" literally. The supported wording is "sharing everything except per-worktree files such as `HEAD`, `index`, etc."

---

## 2. gitleaks

Sources: https://github.com/gitleaks/gitleaks/blob/master/README.md and https://github.com/gitleaks/gitleaks-action/blob/master/README.md. Latest gitleaks release: **v8.30.1** (published 2026-03-21, https://github.com/gitleaks/gitleaks/releases/latest).

### Commands

VERBATIM (`gitleaks --help` output as shown in the README):
```
Available Commands:
  completion  Generate the autocompletion script for the specified shell
  dir         scan directories or files for secrets
  git         scan git repositories for secrets
  help        Help about any command
  stdin       detect secrets from stdin
  version     display gitleaks version
```
Quote: "⚠️ v8.19.0 introduced a change that deprecated `detect` and `protect`. Those commands are still available but are hidden in the `--help` menu." / "There are three scanning modes: `git`, `dir`, and `stdin`."

VERBATIM examples from the README:
```
gitleaks git -v --log-opts="--all commitA..commitB" path_to_repo
gitleaks dir -v path_to_directory_or_file
cat some_file | gitleaks -v stdin
```
https://github.com/gitleaks/gitleaks/blob/master/README.md#commands

### pre-commit

VERBATIM:
```
repos:
  - repo: https://github.com/gitleaks/gitleaks
    rev: v8.24.2
    hooks:
      - id: gitleaks
```
https://github.com/gitleaks/gitleaks/blob/master/README.md#pre-commit

- The README still shows `rev: v8.24.2`; latest tag is `v8.30.1`. The README's own step 3: "Auto-update the config to the latest repos' versions by executing `pre-commit autoupdate`".
- Alternative hook id: `gitleaks-docker`.
- Skip once: `SKIP=gitleaks git commit -m "skip gitleaks check"` (VERBATIM from the README).

### GitHub Action (CHANGED: v3, not v2)

VERBATIM:
```yml
name: gitleaks
on:
  pull_request:
  push:
  workflow_dispatch:
  schedule:
    - cron: "0 4 * * *" # run once a day at 4 AM
jobs:
  scan:
    name: gitleaks
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
        with:
          fetch-depth: 0
      - uses: gitleaks/gitleaks-action@v3
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          GITLEAKS_LICENSE: ${{ secrets.GITLEAKS_LICENSE }} # Only required for Organizations, not personal accounts.
```
https://github.com/gitleaks/gitleaks-action/blob/master/README.md

Quotes from the same README:
- "**v3 migrates the GitHub Actions runtime from Node 20 to Node 24.** There are no changes to inputs, outputs, or behavior."
- "**September 16, 2026:** Node 20 is removed from GitHub-hosted runners entirely. `gitleaks-action@v2` will stop working regardless of any opt-out flag."
- "`GITLEAKS_LICENSE` (required for organizations, not required for user accounts): A **gitleaks-action** license can be obtained at gitleaks.io."
- "If you are scanning repos that belong to an organization account, you will need to obtain a free license key".
- "Since v2.0.0 of Gitleaks-Action, the license has changed from MIT to a [license](LICENSE.txt)."
- Config in the action: "You can use `GITLEAKS_CONFIG` to explicitly set a config path _or_ create a `gitleaks.toml` at the root of the repo which will be automatically detected and used by **gitleaks-action**." (Note: the action README says `gitleaks.toml`, the CLI README says `.gitleaks.toml`. Both quoted as written.)

### Config precedence and allowlists

Quote (CLI README, "Load Configuration"): order of precedence is 1. `--config/-c` option, 2. env `GITLEAKS_CONFIG` (file path), 3. env `GITLEAKS_CONFIG_TOML` (file content), 4. "A `.gitleaks.toml` file within the target path". "If none of the four options are used, then gitleaks will use the default config."

VERBATIM (extend the default rules):
```toml
[extend]
# useDefault will extend the default gitleaks config built in to the binary
# the latest version is located at:
# https://github.com/gitleaks/gitleaks/blob/master/config/gitleaks.toml
useDefault = true
```

VERBATIM (global allowlist, trimmed to the first table; the comment lines are from the README):
```toml
# ⚠️ In v8.25.0 `[allowlist]` was replaced with `[[allowlists]]`.
#
# Global allowlists have a higher order of precedence than rule-specific allowlists.
# If a commit listed in the `commits` field below is encountered then that commit will be skipped and no
# secrets will be detected for said commit. The same logic applies for regexes and paths.
[[allowlists]]
description = "global allow list"
commits = [ "commit-A", "commit-B", "commit-C"]
paths = [
  '''gitleaks\.toml''',
  '''(.*?)(jpg|gif|doc)'''
]
```
Also from the README: "In v8.21.0 `[rules.allowlist]` was replaced with `[[rules.allowlists]]`. This change was backwards-compatible"; `[[allowlists]]` has a `targetRules` field since v8.25.0.
https://github.com/gitleaks/gitleaks/blob/master/README.md#configuration

Consequence: the `[[allowlists]]` syntax needs gitleaks >= v8.25.0, so the README's pre-commit `rev: v8.24.2` predates it. Use a newer `rev`.

Inline and per-finding ignores (VERBATIM lines):
```
    discord_client_secret = '8dyfuiRyq=vVc3RRr_edRk-fK__JItpZ'  #gitleaks:allow
```
"You can ignore specific findings by creating a `.gitleaksignore` file at the root of your repo. [...] Add this fingerprint to the `.gitleaksignore` file to ignore that specific secret. [...] Note: this feature is experimental and is subject to change in the future."

### Baseline

VERBATIM:
```
gitleaks git --report-path gitleaks-report.json # This will save the report in a file called gitleaks-report.json
gitleaks git --baseline-path gitleaks-report.json --report-path findings.json
```
Flag as listed in help: `-b, --baseline-path string          path to baseline with issues that can be ignored`. Quote: "A baseline can be any gitleaks report."
https://github.com/gitleaks/gitleaks/blob/master/README.md#creating-a-baseline

---

## 3. Danger JS and the `gh` alternative

Latest danger-js release: **14.1.0** (2026-10-26, https://github.com/danger/danger-js/releases/latest).

### DSL facts

VERBATIM from https://danger.systems/js/reference (GitHubPRDSL):
```
// The number of additional lines in the PR
additions: number
// The number of changed files in the PR
changed_files: number
// The number of deleted lines in the PR
deletions: number
```
Function signatures (same page): `fail(message: MarkdownString, file?: string, line?: number) => void`, `warn(message: MarkdownString, file?: string, line?: number) => void`.

### PR size rule

VERBATIM (example on https://danger.systems/js/ ; note it **warns**, threshold 600):
```js
var bigPRThreshold = 600;
if (danger.github.pr.additions + danger.github.pr.deletions > bigPRThreshold) {
  warn(':exclamation: Big PR (' + ++errorCount + ')');
  markdown('> (' + errorCount + ') : Pull Request size seems relatively large. If Pull Request contains multiple changes, split each into separate PR will helps faster, easier review.');
}
```

COMPOSED `dangerfile.ts` that fails (pieces: `danger.github.pr.additions/deletions` and `fail()` from https://danger.systems/js/reference ; the import line `import { danger, fail, warn } from "danger"` appears in the docs; the docs have no failing size example):
```ts
import { danger, fail } from "danger"

const MAX_CHANGED_LINES = 400
const changed = danger.github.pr.additions + danger.github.pr.deletions
if (changed > MAX_CHANGED_LINES) {
  fail(`PR changes ${changed} lines, limit is ${MAX_CHANGED_LINES}. Split it.`)
}
```

### Source changed without tests

VERBATIM from https://danger.systems/js/guides/the_dangerfile ("Working with files"):
```ts
import { danger } from "danger"

const docs = danger.git.fileMatch("**/*.md")
const app = danger.git.fileMatch("src/**/*.ts")
const tests = danger.git.fileMatch("*/__tests__/*")

if (docs.edited) {
  message("Thanks - We :heart: our [documentarians](http://www.writethedocs.org/)!")
}

if (app.modified && !tests.modified) {
  warn("You have app changes without tests.")
}
```

### GitHub Actions

Install (https://danger.systems/js/guides/getting_started): "run `yarn add danger --dev; yarn danger init`".

VERBATIM (indented version from the danger-js source docblock that the docs page is generated from, https://github.com/danger/danger-js/blob/main/source/ci_source/providers/GitHubActions.ts ; the rendered page https://danger.systems/js/guides/getting_started#github-actions shows the same lines with indentation stripped). Stale as written: Node 10, `checkout@master`, `setup-node@v1`.
```yaml
name: Node CI
on: [pull_request]

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@master
    - name: Use Node.js 10.x
      uses: actions/setup-node@v1
      with:
        node-version: 10.x
    - name: install yarn
      run: npm install -g yarn
    - name: yarn install, build, and test
      run: |
        yarn install  --frozen-lockfile
        yarn build
        yarn test
    - name: Danger
      run: yarn danger ci
      env:
        GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```
Quotes (getting_started): "GitHub automatically creates a `GITHUB_TOKEN` secret to use in your workflow. [...] Using this token will post the danger comment as the `github-actions` app user." / "Note: `secrets.GITHUB_TOKEN` will not be available for PRs from forks." / personal token goes in `DANGER_GITHUB_API_TOKEN`.

The docs use `yarn danger ci` everywhere. `npx danger ci` does not appear on the fetched pages: UNCONFIRMED as a documented form.

### No-dependency alternative: `gh pr view --json`

Field list from https://cli.github.com/manual/gh_pr_view (JSON FIELDS; names VERBATIM, backticks removed):
```
additions, assignees, author, autoMergeRequest, baseRefName, baseRefOid, body, changedFiles, closed, closedAt, closingIssuesReferences, comments, commits, createdAt, deletions, files, fullDatabaseId, headRefName, headRefOid, headRepository, headRepositoryOwner, id, isCrossRepository, isDraft, labels, latestReviews, maintainerCanModify, mergeCommit, mergeStateStatus, mergeable, mergedAt, mergedBy, milestone, number, potentialMergeCommit, projectCards, projectItems, reactionGroups, reviewDecision, reviewRequests, reviews, state, statusCheckRollup, title, updatedAt, url
```
Flags on the same page: `--json <fields>`, `-q, --jq <expression>`.

Token in Actions: "`GH_TOKEN`, `GITHUB_TOKEN` (in order of precedence): an authentication token that will be used when a command targets `github.com`" (https://cli.github.com/manual/gh_help_environment). GitHub's own example sets `GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}` (https://docs.github.com/en/actions/tutorials/authenticate-with-github_token).

COMPOSED workflow step (field names and flags from the pages above; not executed):
```yaml
- name: PR size gate
  env:
    GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
  run: |
    changed=$(gh pr view "${{ github.event.pull_request.number }}" --repo "$GITHUB_REPOSITORY" \
      --json additions,deletions --jq '.additions + .deletions')
    if [ "$changed" -gt 400 ]; then
      echo "PR changes $changed lines, limit is 400"
      exit 1
    fi
```

---

## 4. Mutation testing

### StrykerJS

Latest release: **v10.1.1** (2026-10-23, https://github.com/stryker-mutator/stryker-js/releases/latest).

VERBATIM (https://stryker-mutator.io/docs/stryker-js/getting-started/):
```
npm init stryker@latest
npx stryker run
```
"After the init is done, inspect the `stryker.config.mjs` file."

`mutate` (https://stryker-mutator.io/docs/stryker-js/configuration/#mutate-string), VERBATIM command-line forms:
```
--mutate "src/**/*.js", "a.js"
--mutate "src/**/*.ts","!src/**/*.spec.ts","!src/**/*.module.ts"
--mutate src/app/home/home.component.ts
--mutate "src/app/home/*.ts","!src/app/home/*.spec.ts"
```
(last one is labelled "if you want to mutate just one specific directory"). Line ranges are also supported: `"src/app.js:1-11"`.

COMPOSED (flag from the lines above, path is an example):
```
npx stryker run --mutate "src/billing/**/*.ts","!src/billing/**/*.spec.ts"
```

`thresholds` (same page, #thresholds-object; values VERBATIM, backticks and layout condensed):
```
Default: { high: 80, low: 60, break: null }
Command line: none
Config file: "thresholds": { "high": 80, "low": 60, "break": null }
```
"`mutation score < break`: Error! Stryker will exit with exit code 1, indicating a build failure." / "Set `break` to `null` (default) to never let your build fail." Note "Command line: none": `break` is config-file only.

Incremental (https://stryker-mutator.io/docs/stryker-js/incremental/): "Available since Stryker 6.2".
```
npx stryker run --incremental
```
"StrykerJS stores the previous result in a "reports/stryker-incremental.json" file (determined by the --incrementalFile option)." `--force` reruns everything: "Run all mutants, even if `incremental` is provided and an incremental file exists."

HTML report path: **CONFLICT between two primary sources.**
- Docs page https://stryker-mutator.io/docs/stryker-js/configuration/#htmlreporter-object : "Default: `{ fileName: "reports/mutation.html" }`"
- Schema in the repo https://github.com/stryker-mutator/stryker-js/blob/master/packages/api/schema/stryker-core.json : `"default": "reports/mutation/mutation.html"` (and `jsonReporter` default `reports/mutation/mutation.json`).
The schema is what the tool reads, so `reports/mutation/mutation.html` is the likelier real default; not verified by running it. Safe wording: set `htmlReporter.fileName` explicitly.

Reporters (configuration page): "These reporters can be used out of the box: `html`, `json`, `progress`, `clear-text`, `dots`, `dashboard` and `event-recorder`. By default, `clear-text`, `progress`, `html` are active if no reporters are configured."

Dashboard (https://stryker-mutator.io/docs/General/dashboard/): "Enabling the dashboard reporter is done by adding `"dashboard"` to the `"reporters"` configuration." API key via the `STRYKER_DASHBOARD_API_KEY` variable. Options: `--dashboard.project github.com/my-org/my-project`, `--dashboard.version branch-or-tag`, `--dashboard.module my-module`.

### Mutation score definition

Values VERBATIM, laid out as a table by me (https://stryker-mutator.io/docs/mutation-testing-elements/mutant-states-and-metrics/):
```
Detected    killed + timeout
Undetected  survived + no coverage
Covered     detected + survived
Valid       detected + undetected
Invalid     runtime errors + compile errors
Mutation score                        detected / valid * 100
Mutation score based on covered code  detected / covered * 100
```
"Mutation score [...] The total percentage of mutants that were detected. The higher, the better!"

PIT's wording (https://pitest.org/quickstart/maven/ , `mutationThreshold`): "This is a percentage (0-100) representing the fraction of killed mutations out of all mutations."

### Stryker.NET

Source: https://stryker-mutator.io/docs/stryker-net/getting-started/ and https://stryker-mutator.io/docs/stryker-net/configuration/

VERBATIM:
```
dotnet tool install -g dotnet-stryker
dotnet stryker
```
Project-local alternative on the same page: `dotnet new tool-manifest` then `dotnet tool install dotnet-stryker`.

Option lines (flag text VERBATIM, the leading `name:` labels and layout are mine):
```
mutate:   Command line: [-m|--mutate] "**/*Services.cs" -m "!**/*.Generated.cs"
break-at: Command line: [-b|--break-at] 40
thresholds: Default: { high: 80, low: 60, break: 0 }   Command line: N/A
threshold-high: Command line: --threshold-high 90
threshold-low:  Command line: --threshold-low 40
since:    Command line: --since:feat-2
```
"When threshold break is set to anything other than 0 and the mutation score is lower than the threshold Stryker will exit with a non-zero code."

CHANGED: the flag is `--break-at` (`-b`). `--threshold-break` does not exist on the page.

### PIT (Java)

Source: https://pitest.org/quickstart/maven/

VERBATIM:
```xml
<plugin>
    <groupId>org.pitest</groupId>
    <artifactId>pitest-maven</artifactId>
    <version>LATEST</version>
</plugin>
```
```
mvn test-compile org.pitest:pitest-maven:mutationCoverage
mvn -DwithHistory test-compile org.pitest:pitest-maven:mutationCoverage
```
"This will output an html report to target/pit-reports/YYYYMMDDHHMI." Same page, `timestampedReports`: "When set to true, PIT will create a date and time stamped folder for each output each time it runs. Defaults to false." These two sentences disagree. A non-timestamped `target/pit-reports` is implied by the stated default, not verified by running it. Report goal default: "`${project.build.directory}/pit-reports`".

`targetClasses` VERBATIM (XML form; the page shows no `-DtargetClasses=` command line, so that form is UNCONFIRMED from pitest.org):
```xml
<targetClasses>
    <param>com.mycompany.*</param>
</targetClasses>
```
"If no targetClasses are supplied pitest will automatically determine what to mutate."

`mutationThreshold`: "Mutation score threshold at which to fail the build. This is a percentage (0-100) representing the fraction of killed mutations out of all mutations." / "Please bear in mind that your build may contain equivalent mutations. Careful thought must therefore be given when selecting a threshold." Decimal thresholds need `thresholdPrecision`.

JUnit 5: "JUnit 5 is not supported out of the box, but a plugin can be found here" (https://pitest.org/faq/).
VERBATIM (https://github.com/pitest/pitest-junit5-plugin/blob/master/README.md ; the version numbers in this README example trail its own header, which lists plugin 1.2.3 "Requires pitest 1.19.4 or above"):
```xml
    <plugins>
      <plugin>
        <groupId>org.pitest</groupId>
        <artifactId>pitest-maven</artifactId>
        <version>1.18.2</version>
        <dependencies>
          <dependency>
            <groupId>org.pitest</groupId>
            <artifactId>pitest-junit5-plugin</artifactId>
            <version>1.2.2</version>
          </dependency>
        </dependencies>
      </plugin>
   </plugins>
```
"To activate the plugin it must be placed on the classpath of the pitest tool (**not** on the classpath of the project being mutated)."

Gradle (https://github.com/szpak/gradle-pitest-plugin/blob/master/README.md), VERBATIM:
```groovy
plugins {
    id 'java'
    id 'info.solidsoft.pitest' version '1.19.0'
}

pitest {
    //adds dependency to org.pitest:pitest-junit5-plugin and sets "testPlugin" to "junit5"
    junit5PluginVersion = '1.0.0'    //or 0.15 for PIT <1.9.0
    // ...
}
```
Run with `gradle pitest`. "After the measurements a report created by PIT will be placed in `${PROJECT_DIR}/build/reports/pitest` directory." Options shown in the README: `targetClasses = ['our.base.package.*']`, `pitestVersion = '1.22.1'`, `mutationThreshold.set(40)`.

### mutmut (Python)

Source: https://github.com/boxed/mutmut/blob/3.8.1/README.rst (tag README; `main` is slightly ahead). Latest on PyPI: **3.8.1** (2026-10-28, https://pypi.org/project/mutmut/). Everything quoted below was checked present in the 3.8.1 README unless marked "main only".

VERBATIM:
```
pip install mutmut
mutmut run
```
```
mutmut run "my_module*"
mutmut run "my_module.my_function*"
```
"Mutmut must be run on a system with `fork` support. This means that if you want to run on windows, you must run inside WSL." / "Both strategies require ``os.fork``, so they are POSIX-only."

Config, VERBATIM (README at tag 3.8.1 and main):
```ini
[mutmut]
source_paths=src/
pytest_add_cli_args_test_selection=tests/
```
```toml
[tool.mutmut]
source_paths = [ "src/" ]
pytest_add_cli_args_test_selection= [ "tests/" ]
```
CHANGED: the key is `source_paths`. `paths_to_mutate` is the old name; it is what the README at tag 3.5.0 shows (https://github.com/boxed/mutmut/blob/3.5.0/README.rst). The exact version of the rename is UNCONFIRMED (between 3.5.0 and 3.8.1).

Narrowing within `source_paths`, VERBATIM (`setup.cfg`):
```
only_mutate=
    src/api/*
    src/services/*
do_not_mutate=
    *__tests.py
```

Commands: the README documents `mutmut run`, `mutmut browse` ("where you can see the mutants, retest them when you've updated your tests") and `mutmut apply <mutant>`. `mutmut results` and `mutmut show <mutant_name>` are not described in the README but exist as CLI commands in the source (`def results(all: bool)`, `def show(mutant_name: str)` in https://github.com/boxed/mutmut/blob/main/src/mutmut/__main__.py ; source is `main`, not checked at the 3.8.1 tag). State lives in `mutants/`. The `mutants_dir` setting is main only, not in the 3.8.1 README.

---

## 5. LLM-judge evals

### promptfoo

VERBATIM (https://www.promptfoo.dev/docs/configuration/expected-outputs/model-graded/llm-rubric/):
```yaml
assert:
  - type: llm-rubric
    # Specify the criteria for grading the LLM output:
    value: Is not apologetic and provides a clear, concise answer
```
"`llm-rubric` is promptfoo's general-purpose grader for "LLM as a judge" evaluation." The grader returns:
```
{
  "reason": "<Analysis of the rubric and the output>",
  "score": 0.5, // 0.0-1.0
  "pass": true // true or false
}
```

VERBATIM full config with rubric + `tests` (same page, "Using variables in the rubric"; model ids are as printed on the page):
```yaml
providers:
  - openai:gpt-5
prompts:
  - file://prompt1.txt
  - file://prompt2.txt
defaultTest:
  assert:
    - type: llm-rubric
      value: 'Provides a direct answer to the question: "{{question}}" without unnecessary elaboration'
tests:
  - vars:
      question: What is the capital of France?
  - vars:
      question: How many planets are in our solar system?
```
Override the judge model: `defaultTest.options.provider`, `test.options.provider` or `assert[].provider`. "The built-in OpenAI grader already defaults to `temperature=0`".

Run, VERBATIM (https://www.promptfoo.dev/docs/getting-started/):
```
npx promptfoo@latest init
npx promptfoo@latest eval
npx promptfoo@latest view
```

CI, VERBATIM (https://www.promptfoo.dev/docs/integrations/ci-cd/):
```
# Fail on any test failures
npx promptfoo@latest eval --fail-on-error
# Custom threshold checking
npx promptfoo@latest eval -o results.json
PASS_RATE=$(jq '.results.stats.successes / (.results.stats.successes + .results.stats.failures) * 100' results.json)
if (( $(echo "$PASS_RATE < 95" | bc -l) )); then
  echo "Quality gate failed: Pass rate ${PASS_RATE}% < 95%"
  exit 1
fi
```
VERBATIM workflow from the same page (`.github/workflows/eval.yml`, cut before the quality-gate and upload steps):
```yaml
name: LLM Eval
on:
  pull_request:
    paths:
      - 'prompts/**'
      - 'promptfooconfig.yaml'
jobs:
  evaluate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '24'
          cache: 'npm'
      - name: Cache promptfoo
        uses: actions/cache@v4
        with:
          path: ~/.cache/promptfoo
          key: ${{ runner.os }}-promptfoo-${{ hashFiles('prompts/**') }}
          restore-keys: |
            ${{ runner.os }}-promptfoo-
      - name: Run eval
        env:
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          PROMPTFOO_CACHE_PATH: ~/.cache/promptfoo
        run: |
          npx promptfoo@latest eval \
            -c promptfooconfig.yaml \
            --share \
            -o results.json \
            -o report.html
```
The page's workflow passes `--share`; what it uploads and where was not checked on a fetched page (the CI page only says tags "are included when results are shared"), so review that flag before copying. Dedicated action: `promptfoo/promptfoo-action@v1` ("requires Node.js `>=22.22.0` on the runner"), https://www.promptfoo.dev/docs/integrations/github-action/

### Validating the judge against human labels

promptfoo, "Build a judge: the calibration workflow" (https://www.promptfoo.dev/docs/guides/llm-as-a-judge/):
- "Treat the judge prompt as code: version it, review diffs, and test it against a labeled set."
- "Build 30-50 diverse examples covering success cases, failure modes, and edge cases" with a dev set (`golden.yaml`, "tune rubric here") and a holdout set ("never tune on this").
- "Refine rubric wording until agreement is >90%."
- "If holdout agreement is significantly lower than development agreement, your rubric is overfit."
- "Pin the grader model version when possible" / "Run the holdout set weekly in CI" / "Alert if mean score shifts by more than 0.1".
- "Research from Databricks shows that low-precision scales (binary or 3-point) are more consistent than fine-grained scales like 1-10."

VERBATIM (human label in metadata, `echo` provider replays fixed outputs):
```yaml
- description: 'Capital of France - should fail'
  metadata:
    split: golden
    expected_label: fail
  vars:
    question: 'What is the capital of France?'
    answer: 'Lyon is the capital of France.'
  assert:
    - type: llm-rubric
      value: file://graders/accuracy-rubric.txt
```
```
npx promptfoo eval -c eval/promptfooconfig.yaml -o results.json --no-cache
npx promptfoo eval -c eval/promptfooconfig.yaml --filter-metadata split=holdout -o holdout-results.json --no-cache
```

Anthropic, "Demystifying evals for AI agents" (https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents):
- "LLM-as-judge graders should be closely calibrated with human experts to gain confidence that there is little divergence between the human grading and model grading."
- "To avoid hallucinations, give the LLM a way out, like providing an instruction to return "Unknown" when it doesn't have enough information."
- "grade each dimension with an isolated LLM-as-judge rather than using one to grade all dimensions."
- "We recommend choosing deterministic graders where possible, LLM graders where necessary or for additional flexibility, and using human graders judiciously for additional validation."

Anthropic docs, "Define success criteria and build evaluations" (https://platform.claude.com/docs/en/test-and-evaluate/develop-tests):
- "**LLM-based grading:** Fast and flexible, scalable and suitable for complex judgment. Test to ensure reliability first, then scale."
- "**Code-based grading:** Fastest and most reliable, extremely scalable, but also lacks nuance for more complex judgments that require less rule-based rigidity."

OpenAI, "Evaluation best practices" (https://developers.openai.com/api/docs/guides/evaluation-best-practices):
- "validate agreement against your human labels before optimizing for cost or latency."
- "Once the LLM judge reaches a point where it's faster, cheaper, and consistently agrees with human annotations, scale up"
- "Use pairwise comparison or pass/fail for more reliability"
- Anti-pattern: "Ignoring human feedback: Not calibrating your automated metrics against human evals."

What the vendor pages tell you to measure: **agreement with human labels** (promptfoo gives the >90% figure and the dev/holdout split). TPR/TNR and precision/recall of the judge do **not** appear on any of these four pages: UNCONFIRMED from vendor docs. promptfoo's guide links Hamel Husain's "LLM-as-a-Judge Guide" for the calibration workflow, which was not fetched.

---

## 6. OpenTelemetry Collector

Source: https://opentelemetry.io/docs/collector/configuration/

VERBATIM (the page's own example; extensions block included as printed):
```yaml
receivers:
  otlp:
    protocols:
      grpc:
        endpoint: 0.0.0.0:4317
      http:
        endpoint: 0.0.0.0:4318
exporters:
  otlp_grpc:
    endpoint: otelcol:4317
    sending_queue:
      batch:
extensions:
  health_check:
    endpoint: 0.0.0.0:13133
  pprof:
    endpoint: 0.0.0.0:1777
  zpages:
    endpoint: 0.0.0.0:55679
service:
  extensions: [health_check, pprof, zpages]
  pipelines:
    traces:
      receivers: [otlp]
      exporters: [otlp_grpc]
    metrics:
      receivers: [otlp]
      exporters: [otlp_grpc]
    logs:
      receivers: [otlp]
      exporters: [otlp_grpc]
```
- Exporters are named `otlp_grpc` and `otlp_http` on today's page (the exporters section also shows `otlp_http:` with `endpoint: https://otlp.example.com:4318`). The receiver is still `otlp`. From recall, not fetched: older configs wrote the exporters as `otlp` / `otlphttp`; whether those names still load was not checked.
- Debug exporter: `debug:` with `verbosity: detailed` ("Prior to v0.86.0 use `logging` instead of `debug`").
- Warning on the page: "While it is generally preferable to bind endpoints to `localhost` when all clients are local, our example configurations use the "unspecified" address `0.0.0.0` as a convenience. The Collector defaults to `localhost`."
- Run: `otelcol --config=customconfig.yaml`. Default location: "`/etc/<otel-directory>/config.yaml`".

---

## 7. Dev Containers

Sources: https://containers.dev/implementors/json_reference/ and https://github.com/devcontainers/cli/blob/main/README.md

Key definitions (VERBATIM sentences from the reference):
- `image` (string): "Required when using an image. The name of an image in a container registry (DockerHub, GitHub Container Registry, Azure Container Registry) that `devcontainer.json` supporting services / tools should use to create the dev container."
- `features` (object): "An object of Dev Container Feature IDs and related options to be added into your primary container." Example on the page: `"features": { "ghcr.io/devcontainers/features/github-cli": {} }`
- `forwardPorts` (array): "An array of port numbers or `"host:port"` values (e.g. `[3000, "db:5432"]`) that should always be forwarded from inside the primary container to the local machine (including on the web)."
- `containerEnv` (object): "A set of name-value pairs that sets or overrides environment variables for the container." Example: `"containerEnv": { "MY_VARIABLE": "${localEnv:MY_VARIABLE}" }`. "it will also be static for the life of the container - you must rebuild the container to update the value."
- `runArgs` (array): "An array of Docker CLI arguments that should be used when running the container. Defaults to `[]`." Example: `"runArgs": [ "--cap-add=SYS_PTRACE", "--security-opt", "seccomp=unconfined" ]`
- `postCreateCommand` (string, array, object): "This command is the last of three that finalizes container setup when a dev container is created. It happens after `updateContentCommand` and once the dev container has been assigned to a user for the first time."
- "If one of the lifecycle scripts fails, any subsequent scripts will not be executed."

COMPOSED minimal `devcontainer.json` (keys and the `features` / `containerEnv` / `runArgs` example values are from the reference above; the image name and the `postCreateCommand` value are placeholders of mine, not from any fetched page, and not run):
```json
{
  "image": "<your-registry>/<your-image>:<tag>",
  "features": { "ghcr.io/devcontainers/features/github-cli": {} },
  "forwardPorts": [3000],
  "containerEnv": { "MY_VARIABLE": "${localEnv:MY_VARIABLE}" },
  "runArgs": ["--cap-add=SYS_PTRACE"],
  "postCreateCommand": "<project setup command>"
}
```

CLI, VERBATIM (devcontainers/cli README):
```
npm install -g @devcontainers/cli
devcontainer up --workspace-folder <path-to-vscode-remote-try-rust>
devcontainer exec --workspace-folder <path-to-vscode-remote-try-rust> cargo run
```
"`devcontainer up` - Spins up containers with `devcontainer.json` settings applied". `devcontainer up --workspace-folder .` is the same flag with `.` as the path.

---

## 8. StepSecurity harden-runner

Sources: https://github.com/step-security/harden-runner/blob/main/README.md , https://github.com/step-security/harden-runner/blob/main/action.yml , https://docs.stepsecurity.io/github-actions/harden-runner . Latest release **v2.23.0** (2026-11-18).

VERBATIM (README, "add the following code as the first step in each job"; the README's pinned SHA is v2.21.0, older than the latest tag):
```yaml
steps:
  - name: Harden Runner
    uses: step-security/harden-runner@05e31511f85b41b11d1cf0ef85d0992719546e2c # v2.21.0
    with:
      egress-policy: audit
```

VERBATIM block mode (https://docs.stepsecurity.io/github-actions/harden-runner/workflow-runs):
```yaml
name: Harden Runner
uses: step-security/harden-runner@v2
with:
  egress-policy: block
  disable-telemetry: true
  allowed-endpoints: >
    api.github.com:443
    github.com:443
```
VERBATIM allow list with wildcard (https://docs.stepsecurity.io/github-actions/harden-runner/policy-store):
```yaml
egress-policy: block
allowed-endpoints: >
  *.googleapis.com:443
  imasdk.googleapis.com:80
```

Inputs (VERBATIM descriptions from action.yml):
- `egress-policy`: "Policy for outbound traffic, can be either audit or block" with `default: "block"` (the README examples always set it explicitly to `audit`).
- `allowed-endpoints`: "Only these endpoints will be allowed if egress-policy is set to block"
- `denied-endpoints`: "These endpoints will be denied when endpoint blocking is enabled"
- `disable-sudo`: "Note: This parameter will be deprecated in the future. Please use disable-sudo-and-containers instead."

What it does (README, "Why Choose Harden-Runner?"): "**Prevent Exfiltration:** Prevent the exfiltration of CI/CD secrets and source code." / "**Detect Tampering:** Identify source code modifications during builds." / "**Anomaly Detection:** Spot unusual dependencies and workflow behaviors." Community tier: "Each outbound network connection, file operation, and process execution is mapped to the exact step, job, and workflow where it occurs." / "Harden-Runner builds a baseline for each job based on past outbound network connections."

Licensing limits (README): "The Community tier is free for **public repositories on GitHub-hosted runners**". Table: "Private repositories (any runner type) | **Enterprise** (paid) only". "Without a subscription, the Harden-Runner action is a no-op on self-hosted runners: the step succeeds and your workflow passes, but nothing is monitored".

Limitations (https://github.com/step-security/harden-runner/blob/main/docs/limitations.md): "Harden-Runner is not supported when job is run in a container with built-in labels such as `ubuntu-latest`, as it needs sudo access on the Ubuntu VM to run." Not supported on `ubuntu-slim`.

---

## 9. Spec-driven tools

### GitHub Spec Kit

Sources: https://github.com/github/spec-kit/blob/main/README.md and `docs/` in the same repo. Latest release **v1.4.5** (2026-11-25).

Install, VERBATIM (README "Get started"; "You need Python 3.11+, uv, and a supported AI coding agent"):
```bash
uv tool install specify-cli
specify init my-project --integration copilot
cd my-project
```
One-time form, VERBATIM (https://github.com/github/spec-kit/blob/main/docs/install/one-time.md):
```
uvx --from git+https://github.com/github/spec-kit.git specify init <PROJECT_NAME>
uvx --from git+https://github.com/github/spec-kit.git@vX.Y.Z specify init <PROJECT_NAME>
uvx --from git+https://github.com/github/spec-kit.git specify init . --integration copilot
```
CHANGED: the README's primary install is now `uv tool install specify-cli` (PyPI). The `uvx --from git+...` form still exists but is filed under "One-time usage". The flag is `--integration <key>`; installation.md says an old CLI fails on `specify init --ai ...`.

Minimal flow, VERBATIM (README; "This example uses GitHub Copilot's default skills syntax"):
```text
/speckit-constitution Create principles focused on code quality, testing, and maintainability.
/speckit-specify Build a photo organizer with albums grouped by date and a tile preview of each album.
/speckit-plan Use Vite with vanilla JavaScript. Keep images local and store metadata in SQLite.
/speckit-tasks
/speckit-implement
/speckit-converge
```
Full order, VERBATIM (https://github.com/github/spec-kit/blob/main/docs/reference/agentic-sdd.md):
```text
/speckit.constitution -> /speckit.specify -> /speckit.clarify -> /speckit.plan -> /speckit.checklist -> /speckit.tasks -> /speckit.analyze -> /speckit.implement -> /speckit.converge
```

Spelling depends on the agent, VERBATIM table (https://github.com/github/spec-kit/blob/main/docs/integrations/cli.md#command-invocation):

| Integration or mode | SDD example |
| --- | --- |
| GitHub Copilot, default skills mode | `/speckit-specify` |
| Dotted slash-command notation used in the references | `/speckit.specify` |
| Codex, Command Code, ZCode skills | `$speckit-specify` |
| Kimi skills | `/skill:speckit-specify` |

Claude Code (https://github.com/github/spec-kit/blob/main/docs/integrations/claude.md): "Skills are installed as `.claude/skills/speckit-<command>/SKILL.md`. Invoke them in Claude's chat, for example `/speckit-specify`".

CHANGED: `/speckit.*` (dot) is now reference notation; Copilot and Claude Code type `/speckit-*` (hyphen). New commands vs the expected list: `/speckit.checklist` and `/speckit.converge`.

Command purposes (agentic-sdd.md): constitution "Establish or update project principles"; specify "Define requirements and user stories"; clarify "Resolve ambiguity before planning (optional quality gate; formerly `/quizme`)"; plan "Create the technical implementation plan"; tasks "Break the plan into actionable tasks"; analyze "Check artifact consistency after tasks and before implementation (optional quality gate)"; implement "Execute the tasks"; converge "Assess implementation against the artifacts and append remaining work".

Files:
- VERBATIM (https://github.com/github/spec-kit/blob/main/spec-driven.md):
```
# - Generates specs/003-chat-system/spec.md
# - specs/003-chat-system/plan.md
# - specs/003-chat-system/research.md (WebSocket library comparisons)
# - specs/003-chat-system/data-model.md (Message and User schemas)
# - specs/003-chat-system/contracts/ (WebSocket events, REST endpoints)
# - specs/003-chat-system/quickstart.md (Key validation scenarios)
# - specs/003-chat-system/tasks.md (Task list derived from the plan)
```
- Confirmed in source (https://github.com/github/spec-kit/blob/main/scripts/bash/create-new-feature.sh): `SPECS_DIR="$REPO_ROOT/specs"`, `FEATURE_NUM=$(printf "%03d" ...)`, `FEATURE_DIR="$SPECS_DIR/$BRANCH_NAME"`, `SPEC_FILE="$FEATURE_DIR/spec.md"`.
- Constitution path: `.specify/memory/constitution.md` (docs/how-to/persisting-specs.md; spec-driven.md writes it as `memory/constitution.md`).
- Active feature tracking (docs/quickstart.md): "Spec Kit tracks the active feature by the feature directory recorded in `.specify/feature.json` [...] **not** from the checked-out Git branch — no Git required. The opt-in **git** extension adds numbered feature branches (e.g. `001-feature-name`)".

### Kiro specs

Sources: https://kiro.dev/docs/specs/ and https://kiro.dev/docs/specs/best-practices/ (page updated September 25, 2026).

"Every spec generates three key files that form the foundation of your specification: requirements.md (or bugfix.md) - Captures user stories, acceptance criteria, or bug analysis in structured notation; design.md - Documents technical architecture, sequence diagrams, and implementation considerations; tasks.md - Provides a detailed implementation plan with discrete, trackable tasks".

VERBATIM directory example (best-practices):
```
.kiro/specs/
├── user-authentication/       # Login, signup, password reset
├── product-catalog/           # Product listing, search, filtering
├── shopping-cart/             # Add to cart, quantity updates, checkout
├── payment-processing/        # Payment gateway integration, order confirmation
└── admin-dashboard/           # Product management, user analytics
```
So the path is `.kiro/specs/<feature>/{requirements.md|bugfix.md, design.md, tasks.md}`. The docs show the folder tree and name the three files; a single tree listing the files inside a feature folder was not on the fetched pages. Reference a spec in chat with `#spec:user-authentication ...`.

### OpenSpec

Source: https://github.com/Fission-AI/OpenSpec/blob/main/README.md . Latest release **v2.2.0** (2026-11-24).

Install, VERBATIM:
```bash
curl -fsSL https://openspec.dev/cli/install.sh | sh
```
```bash
cd your-project
openspec init
```
"Prefer a package manager? `npm install -g @fission-ai/openspec@latest` (needs Node.js 22.20.0 or higher) or the official Homebrew formula, `brew install openspec`." Refresh agent files after upgrading: `openspec update`.

Flow, VERBATIM (README "See it in action", trimmed to commands and created files):
```text
You: /openspec-explore
You: /openspec-propose add-dark-mode
AI:  Created openspec/changes/add-dark-mode/
     ✓ proposal.md — why we're doing this, what's changing
     ✓ specs/       — requirements and scenarios
     ✓ design.md    — technical approach
     ✓ tasks.md     — implementation checklist
You: /openspec-apply-change
You: /openspec-archive-change
AI:  Archived to openspec/changes/archive/2025-01-23-add-dark-mode/
```
- "These are skills. Most tools invoke them as `/openspec-propose` and Codex as `$openspec-propose`".
- "Coming from 1.x and its `/opsx:*` commands? See Upgrade to 2.0".
- Expanded profile skills: `openspec-new-change`, `openspec-continue-change`, `openspec-ff-change`, `openspec-verify-change`, `openspec-bulk-archive-change`, `openspec-onboard`; "select it with `openspec config profile` and apply with `openspec update`".
- Layout: `openspec/specs/` (README: "browse this repo's live specs") and `openspec/changes/<change-name>/` with `proposal.md`, `specs/`, `design.md`, `tasks.md`; archived to `openspec/changes/archive/<date>-<change-name>/`.

CHANGED: OpenSpec is on 2.x; the README says the 1.x `/opsx:*` commands are replaced by `/openspec-*` skills. Other CLI subcommands (beyond `openspec init`, `openspec update`, `openspec config profile`) are not on the fetched README: UNCONFIRMED.

---

## 10. AGENTS.md

Source: https://agents.md/

- Definition: "A simple, open format for guiding coding agents, used by over 60k open-source projects." / "Think of AGENTS.md as a README for agents: a dedicated, predictable place to provide the context and instructions to help AI coding agents work on your project."
- Location: "Create an AGENTS.md file at the root of the repository."
- Nesting: "Large monorepo? Use nested AGENTS.md files for subprojects. Place another AGENTS.md inside each package. Agents automatically read the nearest file in the directory tree, so the closest one takes precedence and every subproject can ship tailored instructions. For example, at time of writing the main OpenAI repo has 88 AGENTS.md files."
- Precedence: "The closest AGENTS.md to the edited file wins; explicit user chat prompts override everything."
- Format: "No. AGENTS.md is just standard Markdown. Use any headings you like; the agent simply parses the text you provide."
- Stewardship: "AGENTS.md is now stewarded by the Agentic AI Foundation under the Linux Foundation." Footer: "Copyright © AGENTS.md a Series of LF Projects, LLC". Origin: "AGENTS.md emerged from collaborative efforts across the AI software development ecosystem, including OpenAI Codex, Amp, Jules from Google, Cursor, and Factory."
- Tools listed on the home page: Codex (OpenAI), Jules (Google), Factory, Aider, goose, opencode, Zed, Warp, VS Code, Devin (Cognition), Autopilot & Coded Agents (UiPath), Junie (JetBrains), Amp, Cursor, RooCode, Gemini CLI (Google), Kilo Code, Phoenix, Semgrep, Coding agent (GitHub Copilot), Ona, Windsurf (Cognition), Augment Code; plus a "View all supported agents" link that was not expanded. Claude Code is not in the visible list.
- Per-tool config shown on the page: Aider `.aider.conf.yml` with `read: AGENTS.md`; Gemini CLI `.gemini/settings.json` with `{ "context": { "fileName": "AGENTS.md" } }`. Migration: `mv AGENT.md AGENTS.md && ln -s AGENTS.md AGENT.md`.

VERBATIM starter:
```markdown
# AGENTS.md
## Setup commands
- Install deps: `pnpm install`
- Start dev server: `pnpm dev`
- Run tests: `pnpm test`
## Code style
- TypeScript strict mode
- Single quotes, no semicolons
- Use functional patterns where possible
```

---

## 11. Threat-model references

### OWASP Top 10 for LLM Applications 2025

Source: https://genai.owasp.org/llm-top-10/ (heading: "2025 Top 10 Risk & Mitigations for LLMs and Gen AI Apps")

LLM01:2025 Prompt Injection · LLM02:2025 Sensitive Information Disclosure · LLM03:2025 Supply Chain · LLM04:2025 Data and Model Poisoning · LLM05:2025 Improper Output Handling · LLM06:2025 Excessive Agency · LLM07:2025 System Prompt Leakage · LLM08:2025 Vector and Embedding Weaknesses · LLM09:2025 Misinformation · LLM10:2025 Unbounded Consumption

Item pages follow the pattern https://genai.owasp.org/llmrisk/llm01-prompt-injection/ , https://genai.owasp.org/llmrisk/llm032025-supply-chain/ , https://genai.owasp.org/llmrisk/llm062025-excessive-agency/

**A 2026 list now exists with different numbering** (https://genai.owasp.org/top-10-for-llm-applications-2026/ , heading "2026 Top 10 Critical Security Risks for LLM Applications"):
LLM01:2026 Prompt Injection · LLM02:2026 Sensitive Information Disclosure · LLM03:2026 Excessive Agency · LLM04:2026 Supply Chain · LLM05:2026 Data and Model Poisoning · LLM06:2026 Unbounded Consumption · LLM07:2026 Misinformation · LLM08:2026 Hidden Context Exposure · LLM09:2026 Vector and Embedding Weaknesses · LLM10:2026 Improper Output Handling.
Its publication date is UNCONFIRMED (not on the fetched page). Always write the year suffix: "LLM03" means Supply Chain in 2025 and Excessive Agency in 2026.

### OWASP Top 10 for Agentic Applications

Published. Exact title on the resource page: "OWASP Top 10 for Agentic Applications for 2026", dated **December 9, 2025** (https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/). Landing page: https://genai.owasp.org/top-10-for-agentic-applications-2026/ ("OWASP Top 10 For Agentic Applications 2026").

ASI01: Agent Goal Hijack · ASI02: Tool Misuse and Exploitation · ASI03: Identity and Privilege Abuse · ASI04: Agentic Supply Chain Vulnerabilities · ASI05: Unexpected Code Execution (RCE) · ASI06: Memory & Context Poisoning · ASI07: Insecure Inter-Agent Communication · ASI08: Cascading Failures · ASI09: Human-Agent Trust Exploitation · ASI10: Rogue Agents

"a globally peer-reviewed framework that identifies the most critical security risks facing autonomous and agentic AI systems. Developed through extensive collaboration with more than 100 industry experts, researchers, and practitioners".

### MCP "Security Best Practices"

Source: https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices (this is where `/specification/latest/basic/security_best_practices` redirects today).

Section headings under "Attacks and Mitigations", in page order: Confused Deputy Problem · Token Passthrough · Server-Side Request Forgery (SSRF) · State Handle Hijacking · Local MCP Server Compromise · OAuth Authorization URL Validation · stdio Transport Security in Proxy Scenarios · Mix-Up Attacks · Localhost Redirect URI Impersonation · CIMD Trust Policies · Scope Minimization.

- Confused deputy: "Attackers can exploit MCP proxy servers that connect to third-party APIs, creating "confused deputy" vulnerabilities. This attack allows malicious clients to obtain authorization codes without proper user consent by exploiting the combination of static client IDs, dynamic client registration, and consent cookies."
- Token passthrough: ""Token passthrough" is an anti-pattern where an MCP server accepts tokens from an MCP client without validating that the tokens were properly issued *to the MCP server* and passes them through to the downstream API."
- Note on the page: "Dynamic Client Registration is deprecated as of protocol version `2026-07-28`."
- State handle hijacking: "MCP is stateless and has no protocol-level sessions. Servers that need state spanning multiple requests mint an explicit handle [...] State handle hijacking is an attack vector where an unauthorized party obtains or guesses such a handle and uses it to access or modify another user's state."
- CHANGED: today's page has no "Session Hijacking" heading. It says: "For guidance on securing the server-assigned session IDs used by protocol version `2025-11-25` and earlier, see Session Hijacking in the 2025-11-25 version of this page" (https://modelcontextprotocol.io/docs/2025-11-25/tutorials/security/security_best_practices#session-hijacking , not fetched).

### Package hallucination ("slopsquatting")

Paper: Spracklen, Wijewickrama, Sakib, Maiti, Viswanath, Jadliwala, "We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs", 34th USENIX Security Symposium (USENIX Security 25).
https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen · https://arxiv.org/abs/2406.10279

Abstract, VERBATIM: "Using 16 popular LLMs for code generation and two unique prompt datasets, we generate 576,000 code samples in two programming languages that we analyze for package hallucinations. Our findings reveal that that the average percentage of hallucinated packages is at least 5.2% for commercial models and 21.7% for open-source models, including a staggering 205,474 unique examples of hallucinated package names".

The paper's term is "package hallucinations" / "package confusion attack". The word "slopsquatting" appears on neither the arXiv nor the USENIX page: a primary source for the term itself is UNCONFIRMED.

### npm

Docs version at fetch time: 12.2.3 (Latest). v11 pages are labelled "Legacy".

- `ignore-scripts` (https://docs.npmjs.com/cli/v12/commands/npm-ci#ignore-scripts): "Default: false. Type: Boolean. If true, npm does not run scripts specified in package.json files. Note that commands explicitly intended to run a particular script, such as `npm start`, `npm stop`, `npm restart`, `npm test`, and `npm run` will still run their intended script if `ignore-scripts` is set, but they will not run any pre- or post-scripts."
  ```
  npm ci --ignore-scripts
  ```
  (COMPOSED from the command and the documented config flag on that page.)
- `npm ci` behaviour: "If dependencies in the package lock do not match those in `package.json`, `npm ci` will exit with an error, instead of updating the package lock."
- `min-release-age` (https://docs.npmjs.com/cli/v12/using-npm/config#min-release-age): "Default: null. Type: null or Number. If set, npm will build the npm tree such that only versions that were available more than the given number of days ago will be installed. If there are no versions available for the current set of dependencies, the command will error." Unit is **days**. Companion: `min-release-age-exclude` ("A list of package names or `minimatch` glob patterns that are exempt").
  - Introduced in npm **11.10.0** (2026-02-11): changelog entry "add min-release-age (#8965)" under `## [11.10.0]`, https://github.com/npm/cli/blob/latest/CHANGELOG.md
  - COMPOSED `.npmrc` line (key and unit from the config page): `min-release-age=7`
- Newer npm also documents `allowScripts` in `package.json`, `--allow-scripts`, `strict-allow-scripts` ("turn the install-script policy from a warning into a hard error"). Seen on the v11/v12 config pages; not investigated further.

### pnpm

- `minimumReleaseAge`, current docs source (https://github.com/pnpm/pnpm.io/blob/main/docs/settings/dependency-resolution.md , rendered under https://pnpm.io/settings ; the text was read from the GitHub source): "Default: **1440**. Type: **number (minutes)**." / "`minimumReleaseAge` defines the minimum number of minutes that must pass after a version is published before pnpm will install it. This applies to **all dependencies**, including transitive ones."
  VERBATIM:
  ```yaml
  minimumReleaseAge: 1440
  ```
  (file: `pnpm-workspace.yaml`)
- Introduced: "Added in: v10.16.0", with "Default: **0**" in the 10.x docs (https://github.com/pnpm/pnpm.io/blob/main/versioned_docs/version-10.x/settings.md).
- Default changed in **v11.0.0** (2026-04-28): "`minimumReleaseAge` is now `1440` (1 day)" (https://github.com/pnpm/pnpm/releases/tag/v11.0.0).
- Units differ: pnpm counts **minutes**, npm counts **days**.
- Exclusions: `minimumReleaseAgeExclude` (string[], by package name).
- Build scripts (https://github.com/pnpm/pnpm.io/blob/main/docs/supply-chain-security.md , rendered at https://pnpm.io/supply-chain-security): "pnpm does not run the build scripts of dependencies unless they are allowed in [allowBuilds]. With [strictDepBuilds] (on by default), an install fails if a dependency has a build script that is not allowed."

### pip

Source: https://pip.pypa.io/en/stable/topics/secure-installs/

- "Enable Hash-checking Mode, by passing `--require-hashes`" and "Disallow source distributions, by passing `--only-binary :all:`".
- "Hash-checking Mode: Added in version 8.0."
- "It is possible to force the hash checking mode to be enabled, by passing `--require-hashes` command-line option. This can be useful in deploy scripts, to ensure that the author of the requirements file provided hashes."
- "By default, when at least one requirement has hashes, hashes become required for all requirements." A `--no-require-hashes` flag exists ("Added in version 26.2").
- COMPOSED from those flags: `pip install --require-hashes --only-binary :all: -r requirements.txt`

---

## 12. Docker Compose project name

Source: https://docs.docker.com/compose/how-tos/project-name/

- "By default, Compose assigns the project name based on the name of the directory that contains the Compose file."
- "Compose uses a project name to isolate environments from each other."
- "On a development host: Create multiple copies of a single environment, useful for running stable copies for each feature branch of a project." / "On a CI server: Prevent interference between builds by setting the project name to a unique build number."
- "Project names must contain only lowercase letters, decimal digits, dashes, and underscores, and must begin with a lowercase letter or decimal digit."
- Precedence, highest to lowest: "The `-p` command line flag." → "The COMPOSE_PROJECT_NAME environment variable." → "The top-level `name:` attribute in your Compose file." → "The base name of the project directory containing your Compose file." → "The base name of the current directory if no Compose file is specified."

COMPOSED from the page: `docker compose -p feature-123 up -d` or `COMPOSE_PROJECT_NAME=feature-123 docker compose up -d`.

Limits of this page: it covers project-name isolation only and does not list which resources the name prefixes. It says nothing about published host ports, so two checkouts that both publish `3000:3000` still collide. A primary quote for the port side was not fetched: UNCONFIRMED. Also follows from the default rule above: two worktrees whose directories have different base names already get different project names.

---

## UNCONFIRMED / changed vs expectation

### Differs from today's docs

Status words: **superseded** = the expected form no longer works or was renamed; **undocumented** = the expected form is not what the docs show (it may still work); **still valid** = works, but is no longer the primary form.

| # | Expected | Status | What the primary source says today |
|---|---|---|---|
| 2 | `gitleaks/gitleaks-action@v2` | superseded | `@v3`. README: `gitleaks-action@v2` stops working once Node 20 is removed from hosted runners (2026-09-16). Pair with `actions/checkout@v6`. |
| 2 | gitleaks `detect` / `protect` | superseded | Deprecated since v8.19.0, hidden from `--help`; use `git`, `dir`, `stdin`. |
| 3 | `npx danger ci` | undocumented | Docs only show `yarn danger ci`. |
| 3 | a failing PR-size rule in the docs | undocumented | Docs example only `warn`s at 600 lines; the `fail()` version is composed. |
| 4 | Stryker.NET `--threshold-break` | superseded | Not on the page. The flag is `-b` / `--break-at`; the `thresholds` object is config-file only. |
| 4 | mutmut `paths_to_mutate` | superseded | `source_paths` in 3.8.1; `paths_to_mutate` is the 3.5.0 name. |
| 4 | `mvn org.pitest:pitest-maven:mutationCoverage` | undocumented | Docs: `mvn test-compile org.pitest:pitest-maven:mutationCoverage`. |
| 4 | `-DtargetClasses=` | undocumented | Only the XML `<targetClasses>` form is on the quickstart page. |
| 4 | Stryker HTML report at `reports/mutation/mutation.html` | conflict | See conflicts below. |
| 9 | Spec Kit install via `uvx --from git+...` | still valid | Primary is `uv tool install specify-cli` + `specify init <name> --integration <key>`; the uvx form is "one-time usage". |
| 9 | `/speckit.constitution` etc. typed with a dot | superseded for Copilot / Claude Code | They type `/speckit-*`; the dotted form is reference notation; Codex uses `$speckit-*`. Also new: `checklist`, `converge`. |
| 9 | OpenSpec commands | superseded | 2.x skills: `/openspec-explore`, `/openspec-propose`, `/openspec-apply-change`, `/openspec-archive-change`; 1.x was `/opsx:*`. |
| 11 | MCP attack class "session hijacking" | superseded | Heading is now "State Handle Hijacking"; the page points to the 2025-11-25 version for Session Hijacking. |

### Worth knowing (not asked, found on the pages)

- gitleaks README's `rev: v8.24.2` trails the latest release v8.30.1; `[[allowlists]]` needs >= v8.25.0.
- StrykerJS `thresholds` has "Command line: none": `break` can only be set in the config file.
- Danger's documented Actions YAML is stale (Node 10, `checkout@master`) and loses its indentation on the rendered site.
- OTel docs example names the exporters `otlp_grpc` / `otlp_http`.
- OWASP published an LLM Top 10 for 2026 with different numbering and a new item "Hidden Context Exposure"; the 2025 list is still online.
- MCP page sections beyond confused deputy and token passthrough: SSRF, State Handle Hijacking, Local MCP Server Compromise, OAuth Authorization URL Validation, stdio Transport Security in Proxy Scenarios, Mix-Up Attacks, Localhost Redirect URI Impersonation, CIMD Trust Policies, Scope Minimization.
- pnpm `minimumReleaseAge` defaults to 1440 minutes since 11.0.0 (0 when added in 10.16.0); npm's `min-release-age` is in days and off by default.
- harden-runner: Community tier is free only for public repos on GitHub-hosted runners; `action.yml` default for `egress-policy` is `block`.

### Conflicts inside primary sources (both sides reported, not resolved)

- StrykerJS HTML report default: docs page `reports/mutation.html` vs repo schema `reports/mutation/mutation.html`.
- PIT report directory: "target/pit-reports/YYYYMMDDHHMI" vs `timestampedReports` "Defaults to false".
- gitleaks config file name: CLI README `.gitleaks.toml` vs action README `gitleaks.toml`.
- pitest-junit5-plugin README: header says 1.2.3 needs pitest 1.19.4+, its Maven example pins 1.18.2 + 1.2.2.
- harden-runner README pins v2.21.0 while the latest release is v2.23.0.

### UNCONFIRMED

- PIT `-DtargetClasses=` on the command line: not on pitest.org quickstart (only the XML `<targetClasses>` form); the Maven mojo source could not be fetched.
- mutmut: the version in which `paths_to_mutate` became `source_paths`; and `mutmut results` / `mutmut show` at tag 3.8.1 (seen only in `main` source, not in the README).
- Judge validation via TPR/TNR or precision/recall: not in the Anthropic, OpenAI or promptfoo pages fetched; they say "agreement" with human labels.
- "Slopsquatting" as a term: absent from the USENIX and arXiv pages; the paper supports the numbers under the name "package hallucination".
- Publication date of the OWASP LLM Top 10 2026.
- OTel: that exporters were previously named `otlp` / `otlphttp` (recall, not fetched) and whether those names still load.
- Docker docs quote on host-port collisions between checkouts (only project-name isolation was fetched).
- Kiro: one tree showing the three files inside `.kiro/specs/<feature>/` (the folder tree and the file names are confirmed separately).
- Full agents.md supported-tools list behind "View all supported agents".
- None of the COMPOSED snippets were executed.
