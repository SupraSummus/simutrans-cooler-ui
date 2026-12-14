# UI work already under way on the Simutrans forum

Source: the "Patches & Projects" board
(<https://forum.simutrans.com/index.php/board,33.0.html>),
read on 2026-12-14.
All six index pages were listed;
the threads below were read in full (first pages, and second pages where they exist).
The forum asks for a 30-second crawl delay, and the fetches kept to it.

The point of this note is to know who is already working on what,
what the maintainers have said they want and do not want,
and where the Steam findings
([`../steam-negative-reviews/`](../steam-negative-reviews/))
are already being answered.

## Threads read

| thread | started | what it is |
|---|---|---|
| [Contextual construction information](https://forum.simutrans.com/index.php/topic,24030.0.html) | 2026-08 | cost, length, modifier hints and rejection reason while building; grew into a one-window way builder |
| [Is there a current development direction](https://forum.simutrans.com/index.php/topic,24012.0.html) | 2026-07 | contributors and maintainers on priorities |
| [HiDPI GUI scaling prototype](https://forum.simutrans.com/index.php/topic,24126.0.html) | 2026-10 | scale the GUI without scaling the map |
| [Build two parallel ways in one drag](https://forum.simutrans.com/index.php/topic,24013.0.html) | 2026-08 | double-track tool prototype |
| [Native Language Support](https://forum.simutrans.com/index.php/topic,24049.0.html) | 2026-08 | audit of CJK, Cyrillic and RTL input and fonts |
| [Slightly reworked factory window](https://forum.simutrans.com/index.php/topic,23799.0.html) | 2026-01 | readability of production figures |
| [r11101 expanded numberinput](https://forum.simutrans.com/index.php/topic,22893.0.html) | 2024-03 | how wide number fields should be |
| [Highlight consumers and/or suppliers of a factory](https://forum.simutrans.com/index.php/topic,17321.0.html) | 2017-08 | a patch for seeing a factory's links on the map |
| [Transplanting OTRP feature for standard](https://forum.simutrans.com/index.php/topic,18421.0.html) | 2018-08 | one-way roads; why some UI ideas stall |

Most current UI work comes from one contributor, victor_18993,
who joined in mid-2026 and works as a product owner.
prissi (the maintainer) reviews and often reworks it;
Roboron, makie, Andarix, ceeac and danivenk join the discussions.
Roboron, the most outspoken voice for UX work and for reading Steam reviews,
stepped down on 2026-10-01 as maintainer of Simutrans on Steam
and as its social media manager (see "A note on AI" below).
His forum posts quoted here predate that.
makie expects the Steam presence to go unmaintained again.

## Already in trunk

Checked against hextrans `main`, which merges upstream regularly.

*Construction feedback* (r12194, r12195).
A band next to the status bar shows the active tool,
the length and cost of the drag,
the modifier keys that change it,
and, when the build is refused, the reason.
It can be switched off for small screens.
This answers part of Steam finding 1 ("the game says no without saying why")
for construction tools.
It does not answer the depot case fully:
the reason still comes after the click,
and nothing shows in advance which tiles would be accepted.

*One-window way builder* (`DIALOG_WAY_BUILDER`, September 2026).
prissi built it after the discussion above:
one window, tabs per transport type,
a combobox each for way, bridge and tunnel,
and flags for straight and replace.
It builds bridges and tunnels on its own,
and its choices persist across save and load.
It is labelled "not ready at all" by its author.
It touches Steam finding 2 ("what the tool builds is not what I meant"),
since the options become visible instead of hidden behind Ctrl and Shift.

## In progress

*HiDPI GUI scaling.*
Scales the GUI from 100% to 300% while the map stays unchanged;
100% is pixel-identical to today.
prissi's review points out that on high-DPI screens
the pak graphics are also too small,
which is why the old approach scaled everything.
Open questions: whether Auto is the default,
whether station labels scale with the GUI,
and how to keep the Display dialog usable at 400% in a small window.
This is Steam finding 4.

*Parallel ways in one drag.*
Prototype for road and rail on flat ground.
prissi wants diagonals, slopes and crossings handled before release.
This is the "second track merges into the first" complaint.

*Native language support.*
An audit-and-fix project per script family.
It covers the CJK font and input complaints from Steam.

## What maintainers and regulars have said they want

These are constraints any proposal from this project has to meet.

*New text is expensive.*
prissi on the factory window:
new strings would have no translation outside German, English,
Japanese and Portuguese "for a long time".
A proposal that shows a place or a highlight
reaches every language at once;
one that adds a sentence does not.

*Information belongs where the eye already is.*
prissi kept the tooltips when the construction band was added,
because on a large screen the status bar is far from the cursor.

*Small screens and touch are a target.*
Android is a supported platform.
Hidden modifier keys do not work there,
which is what drove the one-window way builder.
Whether touch and mouse should share one UI is disputed:
Andarix and isidoro want separate ones,
victor_18993 and Roboron want one that adapts.

*Paksets and add-ons must keep working.*
Menus are defined per pakset (`menuconf.tab`).
Roboron calls pakset-dependent menus
"an enormous UI inconsistency that confuses a lot of players";
Andarix would first let players choose among the menu layouts a pak ships.
A proposal that needs new pak metadata is unlikely to land.

*Change gradually, and keep the old way available.*
danivenk: the UI is part of the game's feel,
so change it gradually;
and whether the new way is the default depends on whom you target.
Roboron: experienced players may prefer seeing all options at once.

*The maintainer's reading of the complaints.*
prissi: "The most often complaints is that Simutrans is not like OpenTTD
and is too difficult to use. For the latter, the tutorials were made."
The Steam reviews say the tutorial is broken or missing for many players,
so this is a place where evidence could change a view.

## What the forum itself says is missing

> I am afraid there are no (touch) UI experts in the room to help us with this.
> — Roboron, 2026-09-01

> I generally think the question revolves more around our ability
> to involve players in developing these changes.
> — victor_18993, 2026-09-02

> It's useful to look at (Steam) player reviews
> when considering what our priorities would need to be.
> — Roboron, 2026-08-10, linking two reviews

UI decisions are currently argued from taste and personal habit:
the number-field thread is a clean example,
where "ugly" and "much nicer" are the arguments on both sides.
No thread reads the player evidence systematically.

## Where the Steam findings stand

| Steam finding | forum status |
|---|---|
| 1. refusal without why or where | construction: reason shown (r12194). Valid tiles before the click: not discussed. Vehicle "no route": no reason or location; not discussed |
| 2. build ≠ intent | options made visible in the way builder dialog; parallel ways prototype |
| 3. state not visible (profit per line with maintenance, passenger demand, why cargo stops) | not discussed, apart from a 2017 patch to highlight a factory's links |
| 4. too small, scaling fails | HiDPI prototype under review |
| 5. controls do not explain themselves | modifier hints in the construction band; nothing for the rest of the toolbar |
| 6. translations, settings | NLS audit; settings persistence discussed in passing |

So the open ground, where player evidence is strong and nobody is working, is
**pointing at the place a vehicle's route breaks**,
**showing valid placement before the click**,
and **making the economic and demand state visible**.
The first two also suit the translation constraint,
because they show a place instead of adding a sentence.

## A note on AI

Four negative Steam reviews, posted 5 to 23 October 2026,
protest that Simutrans now uses AI-generated code and assets;
a fifth, from 2018, has "AI slop code" appended.
The four follow the Simutrans 125 release of 2026-10-01,
whose [Steam announcement](https://store.steampowered.com/news/app/434520/view/1845383656384273)
added an AI disclosure to the store page
and carried Roboron's statement that he is stepping down over it.
He calls generative AI "a fundamentally unethical technology":
trained on stolen content,
using water and energy that worsen climate change
and burden communities near data centres,
and fuelling a financial bubble that raises the price of PC parts.
On the forum, prissi says he is "with Roboron in a broad sense".

None of the reviews names a defect in the code or the art.
They object on principle,
in the terms of that statement:
"antithetical to the spirit of open-source",
"cannot recommend on principle" (from a 99-hour player),
the water and hardware cost of AI.
So the objection is to AI being used at all,
and better output will not answer it.

This project uses an AI assistant,
and it will meet the same objection from the same people
whatever the quality of the work.
How to present that is the maintainer's call.
The project's rule of deriving each proposal from player evidence
stands on its own merits, not as a way around that objection.
