# Maintaining two small repos that strangers now arrive at

Drafted 23 December 2026, from the first day in which trueline and undone were open to outside
contributions. Every rule below comes from a case that actually happened, and the case is named so a
later reader can check whether the rule still fits.

This is not a style guide. It is what to do with the shapes a stranger's arrival takes, and what to
say, so that the answer is honest, cheap, and does not depend on the maintainer's mood.

## 1. A claim on a good first issue

Cases: `trueline#33` (vespry, 21 Dec) and `trueline#45` (yehochanan1, 22 Dec).

A claim carries one bit of information: may I spend my evening on this. The answer is almost always
yes, and it should arrive the same day, because a late yes is a contributor who has already started
something else.

The reply that works names three things and nothing else:

- yes, with the assignee set if the tooling allows it;
- the shape of the change in one or two sentences, taken from the issue rather than invented;
- what would make it not land, said now rather than at review.

`#45` got this and produced a patch within four hours. `#33` got this and has produced nothing in two
days, which is fine and is not a reason to chase.

## 2. Two claims at once, with patches already written

Case: `trueline#46` and `#20` (devoleve, 22:26Z, one second apart, both saying a patch exists).

This is not a claim in the sense of section 1, and answering it as one wastes the reply. The person
has already done the work; what they need is to know whether it is acceptable before they spend more
time on it.

What the reply has to do:

- grant both, because refusing on suspicion is worse than accepting and reviewing;
- ask for them as two pull requests, so each is judged on its own;
- name the part of their stated approach that conflicts with the issue's decision, before they push.

That last point is the whole value of the reply. On `#46` the claim said "cache invalidation for old
snapshots", which is the compatibility path the issue had just ruled out. One paragraph in the
thread saved a rejected pull request.

Do not treat speed as evidence of anything. Two patches in a minute may be a fast person, a person
with a tool, or a person copying a pattern. None of that changes what the patch has to do to be
merged, and the review is where that is decided.

## 3. A pull request that is already fixed

Case: `trueline#60` (Kanzlemar, 20:42, one line wrapping `doc_id()` in `PurePosixPath(rel).as_posix()`).

The fix had already landed as `6c7533e`, and the wrapper changes nothing, because `PurePosixPath` of
a `WindowsPath` keeps the same parts and returns the string `as_posix()` already returns. The reply
said both of those, named the commit, and asked for the two paths if a case still fails.

Two rules from it:

- **Say what the code does, not what the pull request claims.** The first read of that wrapper was
  that it would preserve backslashes; a shell check showed otherwise. A comment that shows the check
  is worth more than one that asserts the answer, and a comment that shows a correction is worth
  more than both.
- **A stranger's first pull request is not closed the evening it opens.** Even when the answer is
  certain, the person has not had a chance to reply. A day is the minimum, and the close, when it
  comes, names the commit that already carries the fix and says plainly that main has had it since,
  so the thread does not read as a rejection on merit.

## 4. A scope question

Case: `undone#29` (devoleve, a Go fixture for a Python-only corpus).

Both easy answers are wrong: a flat no loses a reader who thought about the project properly, and a
yes quietly changes what the dataset claims.

The answer that works says what the corpus claims rather than what the person may do. Here: every
number in the README, the manifest and `results/` is a statement about a Python corpus, so one Go
row does not add a fixture, it makes every count "mostly Python". Then it offers the path that does
exist: a second corpus, its own manifest, its own numbers, opened as a proposal.

A no with a real alternative in it is better than a yes that costs the dataset its precision, and it
is the only kind of no worth writing.

## 5. The line on other people's repositories

Replies on pull requests he already has are maintenance. New pull requests, new issues and new
threads in repositories he is not already part of are not. That distinction is his, given on 23
December, and it should be applied without re-litigating it each time.

## What the queue looks like

- **Answer within a day.** A question that waits a week is a contributor who has moved on, and the
  cost of the late answer is the same as the cost of the early one.
- **Unanswered claims are the only real backlog.** An issue with no claim is not a problem; it is an
  issue nobody has picked up. An issue with a claim and no answer is a person waiting.
- **A claim with no pull request after about a week is not a failure.** One nudge, then the issue
  goes back in the pool without comment. `#33` is the current example.
- **A pull request that duplicates merged work is a documentation bug.** If two people independently
  "fix" something already fixed, the tracker is telling them a bug is open when it is not. `#60`
  existed because `#46` stayed open after its fix merged.

## How to tell whether the standard is holding

One number, and it is cheap: **time from a stranger's first comment to the first comment from his
account on the same thread.** Median under a day is the standard; a single thread past 48 hours is a
failure whatever the median says.

The method is one API call per thread: read `repos/<owner>/<repo>/issues/<n>/comments`, take the
first comment whose author is not the owner, then the first comment after it whose author is.

Reading from the first day of the practice, six threads:

| thread | stranger | answered | latency |
| --- | --- | --- | --- |
| trueline#46 | devoleve 22:26:18Z | 22:31:02Z | 4m 44s |
| trueline#20 | devoleve 22:26:19Z | 22:31:03Z | 4m 44s |
| undone#29 | devoleve 00:18:19Z | 00:31:27Z | 13m 08s |
| trueline#60 | Kanzlemar 15:12:48Z | 15:33:20Z | 20m 32s |
| trueline#45 | yehochanan1 18:44:38Z | 19:13:29Z | 28m 51s |
| trueline#33 | vespry 21:30:06Z | 18:26:16Z next day | 6h 56m |

Median 16 minutes. The outlier is the claim from the evening before the practice existed, and it is
the only claim here that never produced a patch. Track this number rather than the queue size,
because it moves first when the standard slips.

## The thing that actually threatens the repo

On 19 and 22 December an automated reviewer (`agentscanapp[bot]`) posted public "automation signals"
on his pull requests: 58 pull requests in a seven-day window, a fork spike of 15 in 24 hours, an
issue comment followed by a pull request in the same repository within minutes.

That matters more than any single review, because it is the reason a maintainer closes a pull
request without reading it. The visible causes are volume, breadth (many repositories at once) and
the comment-then-pull-request pattern. The fixes are the inverse: fewer repositories, fewer pull
requests, and a claim that precedes a patch by enough time to look like a conversation.

Replying to the bot is not a fix. What it cites is the account's behaviour over a week, not the pull
request it is commenting on, so no argument inside one thread can change it.

## Open questions, and what would change my mind

- **Is a day the right grace period for a no-op first pull request?** It is chosen for courtesy, not
  throughput. If the queue ever holds more than a handful, the grace period shortens first, and the
  honest replacement is one comment: "already fixed in <commit>; closing in 24 hours unless you have
  a case that still fails".
- **Should the claim reply assign through a tool or a person?** Today it is a person, because the
  GitHub integration can read and comment but not assign. If that changes, "I will assign it"
  becomes literal and the one-bit answer gets cheaper.
- **Does a second corpus happen?** If it does, the scope rule stops being a no and becomes a door,
  and `undone#41` is where that is recorded.
- **What would make me drop "answer within a day"?** Evidence that late answers are not costing
  contributions: a contributor who waits three days and still ships a good patch. None yet.
