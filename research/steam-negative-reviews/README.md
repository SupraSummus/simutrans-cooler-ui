# What negative Steam reviews say about the Simutrans UI

Source: every negative review of Simutrans on Steam (app 434520)
as of 2026-12-14, all languages: 171 reviews, 91 of them in English.
`scrape.py` fetches them again from the Steam community hub.
The texts are not committed;
`coding.tsv` links each review and holds the codes it got.

Each review was read in full and coded one at a time
by an AI assistant (Claude), not by a keyword classifier;
no person has checked the codes yet.
A review gets every code it gives evidence for;
a review with only non-UI complaints
(AI-generated code controversy, crashes, multiplayer,
balance, graphics taste, a bare "OpenTTD is better") gets none.

## Who writes them

The median author played **1.2 hours**.
75 of 171 stopped before one hour, 102 before two, 135 before five.
Only 16 played twenty hours or more.

So the negative reviews mostly describe the first hour:
the path from a new map to the first working vehicle.
Most of them compare against OpenTTD,
which many reviewers had already learned in under a day.

The few long-playtime reviews complain about different things,
and those things are where the hardcore and newcomer interests meet (see below).

## Codes

113 of 171 reviews say something about the UI.
93 of those say something more specific than "the UI is bad".

| code | reviews | median hours | what it covers |
|---|---:|---:|---|
| `onboard`  | 54 | 1.3 | no tutorial, tutorial broken, help and wiki useless, outdated or German-only material |
| `clunky`   | 47 | 1.1 | "UI is terrible / confusing / clunky" with nothing more specific |
| `build`    | 16 | 3.7 | the construction tool built something other than what the player meant |
| `why`      | 15 | 1.7 | the game refused or failed and did not say why or where |
| `discover` | 14 | 1.1 | could not find how to do a basic thing, or what a control means |
| `scale`    | 10 | 2.5 | text and buttons too small; scaling up breaks the layout |
| `settings` |  9 | 0.8 | settings that do not stick or do nothing; 25 fps cap; day-night flicker |
| `i18n`     |  9 | 2.9 | partial translations, German left in menus, broken CJK fonts |
| `sched`    |  5 | 1.2 | schedule, line and loading windows |
| `econ`     |  5 | 39.6 | cannot see whether a line pays, or why cargo stopped flowing |
| `paks`     |  5 | 3.3 | which pak to pick, how to install add-ons |
| `signals`  |  4 | 21.7 | cannot tell what a signal guards or why trains block |
| `demand`   |  2 | 3.2 | cannot see where passengers want to go |
| `view`     |  2 | 5.1 | cannot see slopes or behind buildings |
| `select`   |  1 | 191.3 | a click opens the wrong vehicle |

Counts are small and the coding is one unchecked AI pass;
treat the order as rough, the quotes as the evidence.

## Findings

### 1. The game says "no" without saying why or where

This is the sharpest concrete complaint in the first hour.

> Everywhere you click it says 'you can ont build that in this location'.
> [...] Apparently the garage has to go at the end of the road,
> but when you click at the end of the road, nothing.
> — [4.0 h](https://steamcommunity.com/id/SalemFlame/recommended/434520/)

> "You can't build a Depot here." Okay, so how?
> [...] HOW DO I GET VEHICLES WITHOUT A [...] DEPOT!?
> — [0.5 h](https://steamcommunity.com/id/WompyTree/recommended/434520/)

> "Die Damplock konnte den Weg nicht finden" – thanks for the detailed message.
> Why? No idea. Is it the station, the track, is something in the way, is something missing?
> — [8.2 h, translated from German](https://steamcommunity.com/profiles/76561199493356635/recommended/434520/)

> Finally built a line; the first train reached the first station,
> stopped, and said it can't find a route.
> Still no tutorial, not even a hint where the problem is.
> — [3.1 h, translated from Chinese](https://steamcommunity.com/id/notcbw/recommended/434520/)

What the code does today
(checked against hextrans `main`, which tracks upstream here):

* A depot refused today does give a reason,
  "Depots must be built on flat dead-end way tiles!",
  and since r12194 construction tools show their rejection reason
  next to the status bar
  (see [`../forum-patches-and-projects/`](../forum-patches-and-projects/)).
  The reason is text that arrives after the click.
  The player still has to find a tile that qualifies.
  A depot tool could instead mark the valid tiles
  while it is selected, before any click.
* "No route" carries no reason at all.
  `convoi_t` goes to `NO_ROUTE` when `calc_route` fails,
  and `route_t::route_result_t` has only `no_route` and `valid_route`.
  The search knows how far it got:
  the explored tile closest to the target is where the network breaks.
  Showing that tile would answer "where is the problem".

The general principle: a refusal should come before the action
(show where it is allowed), and a failure should point at a place
(show where it went wrong), not only print a sentence.

### 2. What the tool previews is not what it builds

> Despite looking correct on the preview while building,
> the resulting rail would connect up completely differently.
> — [6.6 h, coming from OpenTTD](https://steamcommunity.com/id/ondradoksy/recommended/434520/)

> More than once I had to tear sections down again,
> because they had "intelligently" connected to others.
> [...] Routes that went well past the target
> (and then merged with old track again, since that is the "fastest" way).
> — [2.0 h, translated from German](https://steamcommunity.com/profiles/76561198029801787/recommended/434520/)

> When I build a super-long track and make it double track,
> the second track unites with the first track!
> — [71.4 h](https://steamcommunity.com/id/NatioisAGamer2011/recommended/434520/)

> Once you set the start and end point it lays the line by itself,
> so you can't lay track the way you want.
> — [1.4 h, translated from Japanese](https://steamcommunity.com/profiles/76561198080176824/recommended/434520/)

The route-finding builder is a Simutrans strength for veterans
and the most common source of "the game fights me" for newcomers.
The `build` code has a higher median playtime (3.7 h)
than the first-hour codes:
it hits the people who got past the start and began to build.

### 3. State the player needs is not visible

Rarer, and mostly from players who stayed:

> It is hard to tell if a line/vehicle makes profit,
> there are at least three different places where it tells you how much it make
> and they all different.
> And of course it does not include the maintenance costs on the tracks/road.
> — [191.3 h](https://steamcommunity.com/id/duvmik/recommended/434520/)

> Your passengers will want to go somewhere [...] which is really cool,
> but you might want to see where they actually want to go [...]
> the only way to do this is a bugged map,
> which *sometimes* shows you an orange dot if you stare at it for minutes.
> — [6.3 h](https://steamcommunity.com/id/zukonake/recommended/434520/)

> And then it just stops for a decade at the iron mine. Why?
> [...] The factory is full and has no customers,
> so it's refusing to load more deliveries.
> — [39.6 h](https://steamcommunity.com/id/ice-trance/recommended/434520/)

> For a game where finances matter so much,
> it lacks any data and visualisation of them.
> — [5.6 h, translated from Spanish](https://steamcommunity.com/profiles/76561199011427769/recommended/434520/)

The simulation is deeper than OpenTTD's
(destinations per passenger, supply limits per factory),
and the reviewers who stayed value exactly that.
But the depth is only felt as unexplained failure
when its state cannot be seen.

### 4. Too small, and scaling does not save it

> The UI is terrible, everything is way too small
> and if you scale it up there's not enough space on the screen for the windows.
> — [191.3 h](https://steamcommunity.com/id/duvmik/recommended/434520/)

> The UI text is far too small to read,
> and the option to change font size doesn't actually do anything.
> — [0.2 h](https://steamcommunity.com/id/trekwiz/recommended/434520/)

> Simply making buttons bigger doesn't fix it.
> — [5.0 h](https://steamcommunity.com/id/makemelaugh/recommended/434520/)

The last quote matters:
the reviewer already tried the obvious fix.
Scale is a layout problem (windows that hold many small fields),
not only a font-size problem.

### 5. Controls do not explain themselves

> Even if OpenTTD has roughly the same UI,
> its icons have a real description,
> with a short explanation of what the chosen item is for.
> — [3.7 h, translated from French](https://steamcommunity.com/id/Labonnesaucisse/recommended/434520/)

> The GUI is like a maze for eyes,
> there are thousands infos but we don't know what is related about.
> — [0.3 h](https://steamcommunity.com/id/Electr01111/recommended/434520/)

> trams are confusing because they use BUS STOPS!
> — [1.0 h](https://steamcommunity.com/id/trainmaster132/recommended/434520/)

OpenTTD is the benchmark that reviewers name,
and its interface is not very different in layout.
The difference they point to is that each control says what it is for.

### 6. Surrounding problems that read as "bad UI"

Not UI design, but the player experiences them as UI,
and a UI project should know they exist:
settings that reset or are ignored (`settings`),
the 25 fps default and the day-night cycle,
partial translations with German left over (`i18n`),
help material online mixing Simutrans and Simutrans Extended,
and pak choice changing the rules without saying so (`paks`).

## The hardcore tension

Veterans like the current UI because they know it.
One German reviewer puts both sides:

> After some hours you get used to the structure, which is logical in itself,
> but it is discouraging for beginners.
> [...] I think most of these problems do not weigh much for veterans.
> — [2.0 h, translated from German](https://steamcommunity.com/profiles/76561198029801787/recommended/434520/)

Most of what the first-hour reviewers miss is additive:
showing where an action is allowed,
pointing at the place a route breaks,
a tooltip that says what a control is for,
a preview that matches the result.
None of it moves a button a veteran's hand already knows.
The long-playtime reviews ask for the same kind of thing
(profit per line with maintenance, visible demand, visible factory limits).

So a first direction that serves both groups is
**make the simulation's state and its reasons visible**,
before restyling or rearranging anything.
A rearrangement is the change veterans would resist,
and almost no review asks for one specifically.

## Limits of this source

Negative reviews only: they show what drives people away,
not what keeps the people who stay.
Steam reviewers skew toward players coming from OpenTTD.
Many reviews date from the 2016 Steam launch
and describe an older version;
each claim should be checked against the current game
before it drives a design.
The coding is one pass by an AI assistant, not yet checked by a person.

Next sources worth reading the same way:
the Simutrans forum's beginner help section
(what new players actually ask, in their own words),
and Steam's own discussion board for the game.
