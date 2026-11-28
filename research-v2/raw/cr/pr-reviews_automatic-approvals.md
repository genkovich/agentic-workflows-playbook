> ## Documentation Index
> Fetch the complete documentation index at: https://docs.coderabbit.ai/llms.txt
> Use this file to discover all available pages before exploring further.

> ## Agent Instructions
> Search and read these docs from your coding agent with the [CodeRabbit documentation MCP server](https://docs.coderabbit.ai/mcp).
> Give your coding agent the [CodeRabbit Agent Skill](https://docs.coderabbit.ai/.well-known/agent-skills/index.json) for configuring reviews, running CLI reviews, coding tasks and API calls.

# Automatic Approvals

> Choose which findings cause CodeRabbit to request changes and learn when it automatically approves a pull request.

All Platforms (This feature is available on all supported platforms: GitHub, GitLab, Azure DevOps, and Bitbucket.) | Essentials Plan (This feature is available on Essentials (formerly Pro), Team (formerly Pro+), Advanced, and Enterprise. Please refer to our pricing page for more information about our plans and features.)

With Automatic Approvals, CodeRabbit's review decision follows its feedback. CodeRabbit requests changes for blocking findings and approves the pull request when all [approval requirements](#approval-requirements) are met. Repositories that require approving reviews before merging can count CodeRabbit as one of the reviewers.

Automatic Approvals adds only review decisions. It does not merge the pull request, and your Git provider's other merge requirements still apply. To decide how CodeRabbit's approval combines with human reviews, see [Choose an approval policy](https://docs.coderabbit.ai/pr-reviews/approval-policies.md).

![GitHub pull request merge box showing a changes requested review from coderabbitai\[bot\] and merging blocked](https://mintcdn.com/coderabbit/N5RZvrAPwAPwn-SE/assets/images/changes-requested.png?fit=max\&auto=format\&n=N5RZvrAPwAPwn-SE\&q=85\&s=130eae8ae2948a12a11e65ff2768e94a)

A GitHub pull request blocked by CodeRabbit's request-changes review

## How it works

**1. CodeRabbit reviews a commit**

If the review finds a blocking issue, CodeRabbit requests changes on platforms that support that review decision.

**2. You address the feedback**

Push changes to the pull request and let CodeRabbit review the new commit.

**3. CodeRabbit resolves addressed threads**

On a new push, CodeRabbit can check its open threads and resolve those whose findings the changes address. See [What happens to review comments after a push](https://docs.coderabbit.ai/guides/code-review-overview.md#what-happens-to-review-comments-after-a-push).

**4. CodeRabbit checks the approval requirements**

CodeRabbit approves only when every [approval requirement](#approval-requirements) is met.

**5. CodeRabbit approves the reviewed commit**

Immediately before approving, CodeRabbit checks that the pull request HEAD has not changed.

### Approval requirements

CodeRabbit approves a pull request only when all of these are true:

* The latest commit has a completed CodeRabbit review, unless you let CodeRabbit [approve skipped reviews](#approve-skipped-reviews).
* All required review threads are resolved.
* No [Pre-Merge Check](https://docs.coderabbit.ai/pr-reviews/pre-merge-checks.md) is failing.
* The pull request is within any configured [risk limits](https://docs.coderabbit.ai/pr-reviews/approval-risk-limits.md).
* No matching [team or path override](https://docs.coderabbit.ai/pr-reviews/approval-risk-limits.md#require-human-approval-for-teams-or-paths) disables approval.

If every changed file is excluded by path filters, CodeRabbit skips the review content but still checks the other requirements and can approve the pull request. With a risk limit set, it withholds approval instead, because the commit has no risk assessment.

On GitLab, discussion handling depends on what triggers the approval check. When resolving a discussion triggers the check, CodeRabbit waits until GitLab reports that all blocking discussions are resolved. When a clean CodeRabbit review triggers the check, CodeRabbit checks only discussions that it created.

## Turn on Automatic Approvals

Automatic Approvals is off by default. Turn it on for a repository or an organization:

> [tab] Configuration file
>
> Add `reviews.auto_approvals.enabled` to `.coderabbit.yaml` in your repository or central configuration repository:
>
> ```yaml .coderabbit.yaml theme={null}
> reviews:
>   auto_approvals:
>     enabled: true
> ```

> [tab] Web interface
>
> Open the [repository or organization settings](https://docs.coderabbit.ai/configuration/web-app.md), set **View mode** to **All Settings**, and go to **Reviews → General**. In the **Automatic approvals** section, turn on **Automatic approvals**, and save your changes.

CodeRabbit's approval counts toward your Git provider's required approvals. Before you turn the feature on, decide how many approvals a pull request needs and whether higher-risk changes should need human approval. [Choose an approval policy](https://docs.coderabbit.ai/pr-reviews/approval-policies.md) walks through the common setups.

## Set the minimum blocking severity

With Automatic Approvals enabled, use `min_blocking_severity` to choose which findings cause CodeRabbit to request changes or withhold approval. Leave the setting unset to keep the default behavior, in which actionable findings block automatic approval regardless of severity.

* `major` blocks on Major and Critical findings.
* `critical` blocks on Critical findings and keeps Major findings advisory.

Findings below the threshold stay visible with their original severity, and their discussions can stay open. Actionable findings without a severity still block approval. The threshold applies to inline and summary findings. If a blocking summary finding applies to the latest commit, CodeRabbit can withdraw an earlier approval on platforms that support withdrawal.

> [tab] V2 YAML
>
> ```yaml .coderabbit.yaml theme={null}
> reviews:
>   auto_approvals:
>     enabled: true
>     min_blocking_severity: critical
> ```

> [tab] V3 YAML
>
> ```yaml .coderabbit.yaml theme={null}
> version: 3
> reviews:
>   behavior:
>     auto_approvals:
>       enabled: true
>       min_blocking_severity: critical
> ```

> [tab] Web interface
>
> In [repository or organization settings](https://docs.coderabbit.ai/configuration/web-app.md), set **View mode** to **All Settings** and go to **Reviews → General**. Under **Automatic approvals**, turn on **Automatic approvals**, set **Minimum blocking severity**, and save your changes.

For [TypeScript authoring](https://docs.coderabbit.ai/configuration/typescript.md), use `@coderabbitai/config` version 5.1.0 or later for type support.

The other [approval requirements](#approval-requirements) still apply. Your Git provider can also require you to resolve advisory discussions before merging.

## Approve skipped reviews

By default, a pull request stays unapproved while CodeRabbit intentionally skips its review, for example because the pull request is a draft, reviews are paused, the author is ignored, or the pull request has too many files or diffs that are too large to review. Turn on skipped-review approval to let CodeRabbit approve in these cases:

> [tab] Configuration file
>
> Set [`reviews.auto_approvals.approve_on_skipped_review`](https://docs.coderabbit.ai/reference/configuration#param-reviews-auto-approvals-approve-on-skipped-review) to `true`:
>
> ```yaml .coderabbit.yaml theme={null}
> reviews:
>   auto_approvals:
>     enabled: true
>     approve_on_skipped_review: true
> ```

> [tab] Web interface
>
> Open the [repository or organization settings](https://docs.coderabbit.ai/configuration/web-app.md), set **View mode** to **All Settings**, and go to **Reviews → General**. In the **Automatic approvals** section, turn on **Approve skipped reviews**, and save your changes.

The setting has an effect only when Automatic Approvals is turned on. A review that fails or is cancelled doesn't count as skipped, so it never leads to approval. Neither does a review stopped because your organization reached its review rate limit or doesn't have enough usage credits to continue. The other approval requirements still apply: unresolved CodeRabbit threads, failing Pre-Merge Checks, configured risk limits, and disabled overrides still withhold approval.

## Why CodeRabbit hasn't approved

The review summary explains why approval is pending or withheld:

| Situation | What to do |
| - | - |
| The latest review is missing or in progress. | Wait for the review to finish, or comment `@coderabbitai review` if one is not running. |
| The latest review failed. | Check the reported error, then request another review. |
| The review is incomplete because blocking findings could not be published. | Retry the review. CodeRabbit withholds automatic approval and a new Merge Risk score until it completes the review. |
| The latest review was rate-limited. | Comment `@coderabbitai rate limit` to check review availability, then run `@coderabbitai review` after capacity is restored. |
| A required review thread is unresolved. | Address the comment and push a fix, or resolve the thread. |
| A Pre-Merge Check is failing. | Fix the cause, or [ignore the failed checks](https://docs.coderabbit.ai/pr-reviews/pre-merge-checks.md#unblocking-a-pr) for this pull request. |
| A new commit arrived while CodeRabbit was checking the requirements. | Let CodeRabbit review the new commit. It checks the requirements again afterward. |
| The summary shows **Automatic approval withheld**. | A risk limit or a matching override blocks approval. See [When CodeRabbit withholds approval](https://docs.coderabbit.ai/pr-reviews/approval-risk-limits.md#when-coderabbit-withholds-approval). |

If a blocking finding cannot be published, the commit status fails when `reviews.fail_commit_status` (V2) or `reviews.behavior.status.fail_on_error` (V3) is enabled. Otherwise, the success status describes the incomplete review.

During a rate-limited run, CodeRabbit may still resolve threads that the new changes addressed, but the approval stays pending because the latest commit has no completed review.

## Approve or resolve on demand

Post `@coderabbitai approve` or `@coderabbitai resolve` as a top-level pull request comment to skip the wait. Both commands resolve CodeRabbit's review threads. With Automatic Approvals turned on, both can also approve the pull request without a completed review of the latest commit and without passing Pre-Merge Checks. A [resolve command](https://docs.coderabbit.ai/reference/review-commands.md#resolve) posted as a thread reply closes that discussion only.

The commands do not bypass [risk limits or disabled overrides](https://docs.coderabbit.ai/pr-reviews/approval-risk-limits.md). The risk assessment comes from a completed review, so when a limit is set, the latest commit needs a completed review before either command can approve. CodeRabbit also checks, immediately before approving, that the pull request HEAD has not changed. If every approved commit must have a completed review, run `@coderabbitai review` first.

### Limit author approval commands

By default, pull request authors can use both top-level commands on their own pull requests. Set [`reviews.auto_approvals.allow_author_approval`](https://docs.coderabbit.ai/reference/configuration#param-reviews-auto-approvals-allow-author-approval) to `false` to prevent this:

```yaml .coderabbit.yaml theme={null}
reviews:
  auto_approvals:
    enabled: true
    allow_author_approval: false
```

Anyone other than the author can still use the commands, provided CodeRabbit can identify both the commenter and the author. The pull request's branch configuration cannot turn author approval back on. The commands still honor configured risk limits.

This setting controls the author's top-level commands. Resolving individual threads can still lead to automatic approval once the normal requirements pass. If you need a human review, enforce it through your [Git provider's branch rules](https://docs.coderabbit.ai/pr-reviews/approval-policies.md#configure-github).

## Turn off Automatic Approvals

Set `reviews.auto_approvals.enabled` to `false`, or turn off **Automatic approvals** in the web interface. CodeRabbit then stops requesting changes and approving on new reviews.

Turning the feature off does not remove reviews that CodeRabbit already submitted. On open pull requests, dismiss CodeRabbit's approvals that should no longer count toward your merge rules, and any request-changes reviews that still block merging.

## Configuration

[Approval risk limits](https://docs.coderabbit.ai/pr-reviews/approval-risk-limits.md) explains the risk limits and overrides for teams and paths.

**enabled** `boolean` (default: false)

Request changes for blocking findings. Automatically approve when required threads are resolved, the latest commit is reviewed, pre-merge checks pass, and configured risk limits are satisfied. In GitLab, required discussions must be resolved.

**min\_blocking\_severity** `enum`

Set the lowest finding severity that can block automatic approval. Lower-severity findings remain visible as advisory feedback. Enable automatic approvals to use this setting. Leave it unset to keep the default blocking behavior. Required pre-merge checks, provider discussion rules, and approval risk limits still apply. In Perforce, only published inline findings count toward this threshold. One of: `major`, `critical`

**approve\_on\_skipped\_review** `boolean` (default: false)

When automatic approvals are enabled, allow approval when the entire review is intentionally skipped, such as for a draft pull request or a file limit. Errors and cancelled reviews are excluded. Existing findings, pre-merge checks and configured risk limits still apply.

**max\_merge\_risk** `enum`

Highest inclusive merge risk that permits approval. Omitted limits can be inherited; merge risk is unrestricted only when no configuration source sets a limit. A configured limit requires an assessment covering the current commit. One of: `minimal`, `low`, `moderate`, `high`, `critical`

**allow\_author\_approval** `boolean` (default: true)

Allow pull request authors to use top-level @coderabbitai approve and @coderabbitai resolve commands on their own pull requests. When disabled, another reviewer must run them. The pull request's branch configuration cannot re-enable this permission. Commands still honor approval risk limits. This does not require human review or change automatic approvals after normal review requirements pass.

**max\_security\_risk** `enum`

Highest inclusive security architecture risk that permits approval. Security risk assessments require the Advanced plan or above. Omitted limits can be inherited; security risk is unrestricted only when no configuration source sets a limit. This is separate from Security finding severity. A configured limit requires an assessment covering the current commit. One of: `minimal`, `low`, `moderate`, `high`, `critical`

**overrides\[].enabled** `boolean`

Set to false to withhold approval for matching pull requests, regardless of risk. Omit to use the global setting. Any matching disabled override wins. Review comments and requests for changes continue normally; overrides cannot turn on a globally disabled workflow.

**overrides\[].teams** `array of string`

Apply this override when the pull request author belongs to any listed GitHub team. Use organization/team-slug.

**overrides\[].paths** `array of string`

Apply this override when any changed file matches these repository-relative globs. Uses the same glob syntax as `path_filters`, including ! exclusions. Renames match both old and new paths. When teams and paths are set, both must match. Omit to match all paths.

**overrides\[].max\_merge\_risk** `enum`

Override the global merge-risk limit for matching pull requests. Omit to inherit the global limit. One of: `minimal`, `low`, `moderate`, `high`, `critical`

**overrides\[].max\_security\_risk** `enum`

Override the global security-risk limit for matching pull requests. Omit to inherit the global limit. Security risk assessments require the Advanced plan or above. One of: `minimal`, `low`, `moderate`, `high`, `critical`

Full reference: [Automatic approvals](https://docs.coderabbit.ai/reference/configuration.md#param-reviews-auto-approvals)

### Legacy configuration key

CodeRabbit also reads `reviews.request_changes_workflow` and treats it as `reviews.auto_approvals.enabled`. Use only one of the two keys. If a configuration sets both to different values, CodeRabbit turns off Automatic Approvals for that configuration and reports a configuration error.

## What's next

> [card] [Approval risk limits](https://docs.coderabbit.ai/pr-reviews/approval-risk-limits.md)
>
> Keep higher-risk pull requests for human approval while CodeRabbit approves routine ones.

> [card] [Choose an approval policy](https://docs.coderabbit.ai/pr-reviews/approval-policies.md)
>
> Combine CodeRabbit approvals with human reviews, GitHub branch rules, and Triage merges.

> [card] [Pre-Merge Checks](https://docs.coderabbit.ai/pr-reviews/pre-merge-checks.md)
>
> Configure the quality gates that CodeRabbit verifies before it approves.


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.